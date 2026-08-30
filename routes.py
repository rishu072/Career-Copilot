import json
from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from ai import analyze_resume
from auth import login_required
from db import Session
from models import Report

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def home():
    if "user_id" in session:
        return redirect(url_for("main.dashboard"))
    return render_template("landing.html")


@main_bp.route("/dashboard")
@login_required
def dashboard():
    db = Session()
    try:
        reports = db.query(Report).filter(Report.user_id == session["user_id"]).order_by(Report.created_at.desc()).all()
        parsed = []
        for r in reports:
            try:
                data = json.loads(r.result)
            except Exception:
                data = {"summary": r.result, "overall_score": 0}
            parsed.append({"id": r.id, "created_at": r.created_at,
                          "resume_text": r.resume_text[:150] + "..." if len(r.resume_text) > 150 else r.resume_text,
                          "result": data})
        return render_template("dashboard.html", reports=parsed)
    finally:
        db.close()


@main_bp.route("/analyze", methods=["POST"])
@login_required
def analyze():
    resume_text = request.form.get("resume_text", "").strip()

    # Handle file upload
    f = request.files.get("resume_file")
    if f and f.filename:
        if f.filename.lower().endswith(".pdf"):
            from PyPDF2 import PdfReader
            reader = PdfReader(f)
            resume_text = "\n".join(p.extract_text() or "" for p in reader.pages)
        elif f.filename.lower().endswith(".txt"):
            resume_text = f.read().decode("utf-8", errors="ignore")
        else:
            flash("Upload a PDF or TXT file.", "error")
            return redirect(url_for("main.dashboard"))

    if len(resume_text) < 50:
        flash("Resume text is too short.", "error")
        return redirect(url_for("main.dashboard"))

    result = analyze_resume(resume_text)

    db = Session()
    try:
        report = Report(user_id=session["user_id"], resume_text=resume_text, result=json.dumps(result))
        db.add(report)
        db.commit()
        db.refresh(report)
        flash("Resume analyzed!", "success")
        return redirect(url_for("main.view_report", report_id=report.id))
    except Exception as e:
        db.rollback()
        flash(f"Error saving report: {e}", "error")
        return redirect(url_for("main.dashboard"))
    finally:
        db.close()


@main_bp.route("/report/<int:report_id>")
@login_required
def view_report(report_id):
    db = Session()
    try:
        report = db.query(Report).filter(Report.id == report_id, Report.user_id == session["user_id"]).first()
        if not report:
            flash("Report not found.", "error")
            return redirect(url_for("main.dashboard"))
        try:
            result = json.loads(report.result)
        except Exception:
            result = {"summary": report.result, "overall_score": 0, "skills": [], "strengths": [],
                      "weaknesses": [], "suggestions": [], "career_paths": []}
        return render_template("report.html", report=report, result=result)
    finally:
        db.close()


@main_bp.route("/report/<int:report_id>/delete", methods=["POST"])
@login_required
def delete_report(report_id):
    db = Session()
    try:
        report = db.query(Report).filter(Report.id == report_id, Report.user_id == session["user_id"]).first()
        if report:
            db.delete(report)
            db.commit()
            flash("Report deleted.", "info")
    finally:
        db.close()
    return redirect(url_for("main.dashboard"))
