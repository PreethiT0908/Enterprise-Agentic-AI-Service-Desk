
# agents/knowledge_agent.py

knowledge_base = {

    "VPN": [
        "Verify internet connectivity",
        "Update VPN credentials",
        "Reconnect VPN profile",
        "Restart VPN client"
    ],

    "Printer": [
        "Check printer power",
        "Verify printer connection",
        "Restart print spooler",
        "Print a test page"
    ],

    "WiFi": [
        "Check if WiFi is enabled",
        "Restart the router",
        "Forget and reconnect the WiFi network",
        "Update network drivers"
    ],

    "Network": [
        "Check network cable connection",
        "Restart network adapter",
        "Verify IP configuration",
        "Check DNS settings"
    ],

    "Server": [
        "Check whether the file server is reachable",
        "Verify server availability with the server administrator",
        "Check network connectivity and DNS resolution",
        "Verify shared folder path",
        "Check user access permissions",
        "Verify file-sharing service status",
        "Check server storage availability",
        "Escalate persistent server issues to the server administrator"
    ],

    "Email": [
        "Verify internet connectivity",
        "Check email account configuration",
        "Re-enter email password",
        "Restart email application"
    ],

    "Outlook": [
        "Restart Outlook",
        "Repair Outlook profile",
        "Check mailbox connectivity",
        "Run Outlook in safe mode"
    ],

    "Password Reset": [
        "Verify user identity",
        "Reset account password",
        "Unlock account if locked",
        "Force password change on next login"
    ],

    "Hardware": [
        "Check whether the laptop is connected to its power adapter",
        "Restart the laptop and check whether the issue continues",
        "Check available disk space",
        "Open Task Manager and check CPU and memory usage",
        "Install pending operating system updates",
        "Update laptop device drivers",
        "Check whether the laptop is overheating",
        "Run hardware diagnostics",
        "Escalate persistent hardware problems to the IT support team"
    ],

    "Software Installation": [
        "Verify administrator permissions",
        "Check software compatibility",
        "Download latest installer",
        "Restart system after installation"
    ]
}


def search_knowledge(category):

    solutions = knowledge_base.get(
        category,
        ["No solution found"]
    )

    return {
        "category": category,
        "solutions": solutions
    }
