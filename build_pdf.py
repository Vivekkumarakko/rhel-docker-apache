from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent
STEPS = [
    ("Check Docker", "docker --version", "01-docker-version.png",
     "Confirm the Docker CLI is installed on RHEL."),
    ("Pull Apache", "docker pull httpd:2.4", "02-pull-apache.png",
     "Download the official Apache HTTP Server 2.4 image."),
    ("Start Apache", "docker run -d --name lab-apache -p 127.0.0.1:8082:80 httpd:2.4",
     "03-start-container.png", "Run Apache in the background on RHEL localhost port 8082."),
    ("Inspect containers", "docker ps", "04-running-containers.png",
     "Check that lab-apache is listed with an Up status."),
    ("Verify HTTP", "curl -I http://localhost:8082", "05-http-verification.png",
     "HTTP 200 OK and the Apache header confirm the server responds."),
]


def build():
    width, height = A4
    pdf = canvas.Canvas(str(ROOT / "RHEL-Docker-Apache-Walkthrough.pdf"), pagesize=A4)
    pdf.setTitle("Apache HTTP Server in Docker on RHEL")
    for index, (title, command, screenshot, description) in enumerate(STEPS, 1):
        pdf.setFillColor(colors.HexColor("#17324d"))
        pdf.rect(0, height - 12, width, 12, fill=1, stroke=0)
        pdf.setFont("Helvetica-Bold", 11)
        pdf.drawString(36, height - 43, "RHEL / DOCKER LAB")
        pdf.setFont("Helvetica-Bold", 24)
        pdf.drawString(36, height - 85, f"{index}. {title}")
        pdf.setFont("Helvetica", 11)
        pdf.drawString(36, height - 111, description)
        pdf.setFillColor(colors.HexColor("#edf2f6"))
        pdf.roundRect(36, height - 161, width - 72, 32, 4, fill=1, stroke=0)
        pdf.setFillColor(colors.HexColor("#17324d"))
        pdf.setFont("Courier", min(10, (width - 92) / (len(command) * 0.6)))
        pdf.drawString(46, height - 149, command)
        image = ImageReader(str(ROOT / "screenshots" / screenshot))
        iw, ih = image.getSize()
        scale = (width - 72) / iw
        pdf.drawImage(image, 36, height - 187 - ih * scale, iw * scale, ih * scale)
        pdf.setFont("Helvetica", 9)
        pdf.drawString(36, height - 204 - ih * scale, "Captured from the RHEL 10 VirtualBox terminal.")
        pdf.setStrokeColor(colors.HexColor("#c8d2dc"))
        pdf.line(36, 40, width - 36, 40)
        pdf.drawString(36, 25, "Apache in Docker on RHEL")
        pdf.drawRightString(width - 36, 25, f"{index} / {len(STEPS)}")
        pdf.showPage()
    pdf.save()


if __name__ == "__main__":
    build()
