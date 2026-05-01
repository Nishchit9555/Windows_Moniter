# Whitelist of safe processes
WHITELIST = [
    "explorer.exe",
    "svchost.exe",
    "winlogon.exe",
    "csrss.exe",
    "services.exe",
    "chrome.exe",
    "discord.exe",
    "msmpeng.exe",
    "widgets.exe",
    "msedgewebview2.exe"
]

# Suspicious parent-child relationships
SUSPICIOUS_RELATIONS = [
    ("winword.exe", "cmd.exe"),
    ("winword.exe", "powershell.exe"),
    ("excel.exe", "cmd.exe")
]

# Suspicious directories
SUSPICIOUS_PATHS = [
    "temp",
    "appdata",
    "downloads"
]