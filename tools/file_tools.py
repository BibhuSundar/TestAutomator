import os
import json
import yaml
from pathlib import Path
from typing import Any
from crewai.tools import BaseTool


class ReadInputFilesTool(BaseTool):
    name: str = "Read Input Files"
    description: str = "Read product requirement documents from the data folder. Supports PDF, DOCX, XLSX, TXT, and MD files."

    def _run(self, file_path: str = "") -> str:
        data_dir = Path(os.getenv("INPUT_DATA_DIR", "data"))
        if file_path:
            target = data_dir / file_path
        else:
            md_files = list(data_dir.rglob("*.md"))
            if md_files:
                target = md_files[0]
            else:
                all_files = list(data_dir.rglob("*"))
                all_files = [f for f in all_files if f.is_file()]
                if not all_files:
                    return "No input files found in data/ directory."
                target = all_files[0]
        if not target.exists():
            return f"File not found: {target}"
        ext = target.suffix.lower()
        try:
            if ext == ".pdf":
                import pdfplumber
                text = ""
                with pdfplumber.open(target) as pdf:
                    for page in pdf.pages:
                        text += page.extract_text() or ""
                return text
            elif ext == ".docx":
                from docx import Document
                doc = Document(target)
                return "\n".join(p.text for p in doc.paragraphs)
            elif ext == ".xlsx":
                import openpyxl
                wb = openpyxl.load_workbook(target, read_only=True)
                rows = []
                for sheet in wb.worksheets:
                    for row in sheet.iter_rows(values_only=True):
                        rows.append("\t".join(str(c) for c in row if c is not None))
                return "\n".join(rows)
            else:
                return target.read_text(encoding="utf-8")
        except Exception as e:
            return f"Error reading file {target}: {e}"


class WriteOutputTool(BaseTool):
    name: str = "Write Output"
    description: str = "Write structured output to a file inside the output/<agent_name>/ directory."

    def _run(self, agent_name: str, filename: str, content: str) -> str:
        output_dir = Path(os.getenv("OUTPUT_DIR", "output")) / agent_name
        output_dir.mkdir(parents=True, exist_ok=True)
        filepath = output_dir / filename
        filepath.write_text(content, encoding="utf-8")
        return f"Output written to {filepath}"


class ListDataFilesTool(BaseTool):
    name: str = "List Data Files"
    description: str = "List all files in the data/ input directory."

    def _run(self) -> str:
        data_dir = Path(os.getenv("INPUT_DATA_DIR", "data"))
        if not data_dir.exists():
            return "data/ directory does not exist."
        files = [str(f.relative_to(data_dir)) for f in data_dir.rglob("*") if f.is_file()]
        if not files:
            return "No files found in data/ directory."
        return "\n".join(files)


class ReadSkillFileTool(BaseTool):
    name: str = "Read Skill File"
    description: str = "Read a skill file from the Skills/<agent_name>/ directory."

    def _run(self, agent_name: str) -> str:
        skills_dir = Path(os.getenv("SKILLS_DIR", "Skills")) / agent_name
        if not skills_dir.exists():
            return f"No skill directory found for agent: {agent_name}"
        skill_files = list(skills_dir.glob("*.SKILL.md")) + list(skills_dir.glob("*.md"))
        if not skill_files:
            return f"No skill files found in {skills_dir}"
        return skill_files[0].read_text(encoding="utf-8")
