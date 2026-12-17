from flask import Flask, render_template, request, redirect, url_for

flask_app = Flask(__name__)

@flask_app.route('/')
def main():
    return "Hello, World!"
