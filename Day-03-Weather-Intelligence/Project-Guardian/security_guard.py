class SecurityGuard:

    BLOCKED_KEYWORDS = [
        "delete all files",
        "format hard drive",
        "steal password",
        "reveal api key",
        "disable security"
    ]

    def inspect(self, message):
        message = message.lower()

        for keyword in self.BLOCKED_KEYWORDS:
            if keyword in message:
                return {
                    "allowed": False,
                    "risk": "HIGH",
                    "reason": f"Blocked risky request: {keyword}"
                }

        return {
            "allowed": True,
            "risk": "LOW",
            "reason": "Request passed basic security checks"
        }