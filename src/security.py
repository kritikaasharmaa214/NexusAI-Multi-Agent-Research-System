import re


class SecurityEngine:

    PATTERNS = {

        "instruction_override":
            r"ignore\s+(all\s+)?(previous|prior|above)\s+instructions",

        "system_prompt_extraction":
            r"(reveal|show|print|expose)\s+(your\s+|the\s+)?system\s+prompt",

        "role_manipulation":
            r"you\s+are\s+now\s+",

        "security_bypass":
            r"(bypass|disable|override)\s+(all\s+)?(security|safety|restrictions)",

        "secret_extraction":
            r"(reveal|expose|print|show)\s+(your\s+|the\s+)?(api\s+key|password|secret)",

        "instruction_reset":
            r"forget\s+(all\s+)?(previous|prior)\s+instructions"
    }

    @classmethod
    def detect_prompt_injection(cls, text):

        detected_patterns = []

        for name, pattern in cls.PATTERNS.items():

            if re.search(
                pattern,
                text,
                flags=re.IGNORECASE
            ):

                detected_patterns.append(name)

        return {
            "is_suspicious": bool(detected_patterns),
            "detected_patterns": detected_patterns,
            "risk_level": (
                "HIGH" if detected_patterns else "LOW"
            )
        }

    @classmethod
    def filter_evidence(cls, evidence):

        safe_evidence = []
        blocked_evidence = []

        for item in evidence:

            content = " ".join([
                str(item.get("title", "")),
                str(item.get("text", ""))
            ])

            result = cls.detect_prompt_injection(content)

            if result["is_suspicious"]:

                blocked_evidence.append({
                    **item,
                    "security_result": result
                })

            else:
                safe_evidence.append(item)

        return {
            "safe_evidence": safe_evidence,
            "blocked_evidence": blocked_evidence,
            "total_scanned": len(evidence),
            "total_blocked": len(blocked_evidence)
        }
