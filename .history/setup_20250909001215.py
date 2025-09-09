#!/usr/bin/env python3
"""
Setup script for SMS Service
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="sms-service-twilio",
    version="1.0.0",
    author="SMS Service Team",
    author_email="support@sms.com",
    description="SMS Service sử dụng Twilio API để gửi và nhận tin nhắn",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/sms-service",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Communications :: Telephony",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.7",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "sms-service=main:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
