from flask import Flask, render_template_string

app = Flask(__name__)

MESSAGE = """

    ENTER YOUR MESSAGE HERE IN THIS AREA

"""

MESSAGE.center()

HTML = """
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">

    <!-- Makes it look good on iPhone/Safari -->
    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">

    <title>Happy Birthday! </title>

    <style>

        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            min-height: 100vh;

            display: flex;
            justify-content: center;
            align-items: center;

            font-family: Arial, sans-serif;

            background:
                radial-gradient(circle at top left,
                #fff3a6,
                transparent 40%),

                radial-gradient(circle at bottom right,
                #ffb6d9,
                transparent 40%),

                linear-gradient(
                    135deg,
                    #ffd1e3,
                    #fff1a8
                );

            overflow-x: hidden;
            color: #6b4053;
        }

        /* Floating decorations */

        .heart {
            position: fixed;
            font-size: 25px;
            animation: float 6s linear infinite;
            opacity: 0.7;
            pointer-events: none;
        }

        @keyframes float {
            0% {
                transform: translateY(100vh) rotate(0deg);
                opacity: 0;
            }

            20% {
                opacity: 0.8;
            }

            100% {
                transform: translateY(-10vh) rotate(360deg);
                opacity: 0;
            }
        }

        /* Main card */

        .card {
            width: 90%;
            max-width: 500px;

            padding: 35px 25px;

            text-align: center;

            background: rgba(255, 255, 255, 0.85);

            border-radius: 30px;

            box-shadow:
                0 15px 40px rgba(180, 100, 130, 0.2);

            backdrop-filter: blur(10px);

            animation: appear 1s ease;
        }

        @keyframes appear {
            from {
                opacity: 0;
                transform: translateY(30px);
            }

            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .emoji {
            font-size: 60px;
            margin-bottom: 10px;
        }

        h1 {
            margin: 10px 0;

            font-size: 32px;

            color: #e85d91;
        }

        .subtitle {
            font-size: 16px;
            color: #b8793d;
            margin-bottom: 30px;
        }

        button {
            border: none;

            padding: 15px 25px;

            border-radius: 50px;

            background: #f4a6c1;
            color: white;

            font-size: 16px;

            cursor: pointer;

            box-shadow:
                0 7px 15px rgba(210, 120, 150, 0.25);

            transition: 0.3s;
        }

        button:hover {
            transform: translateY(-3px);
            background: #e889ad;
        }

        /* Letter */

        #letter {
            display: none;

            margin-top: 30px;

            padding: 25px;

            border-radius: 20px;

            background: rgba(255, 248, 214, 0.78);

            text-align: left;

            line-height: 1.8;

            white-space: pre-line;

            animation: letterAppear 1s ease;
        }

        @keyframes letterAppear {

            from {
                opacity: 0;
                transform: scale(0.95);
            }

            to {
                opacity: 1;
                transform: scale(1);
            }

        }

        .signature {
            text-align: center;
            margin-top: 20px;
            font-size: 20px;
        }

        .footer {
            margin-top: 25px;
            font-size: 13px;
            color: #c58b65;
        }

    </style>
</head>


<body>

    <!-- Floating hearts -->

    <div class="heart" style="left:10%; animation-delay:0s;">💗</div>
    <div class="heart" style="left:25%; animation-delay:2s;">🌼</div>
    <div class="heart" style="left:45%; animation-delay:4s;">♡</div>
    <div class="heart" style="left:65%; animation-delay:1s;">💛</div>
    <div class="heart" style="left:85%; animation-delay:3s;">🌷</div>


    <div class="card">

        <div class="emoji">
            🎂
        </div>

        <h1>
            Happy Birthday!
        </h1>

        <div class="subtitle">
            This is for you. 
        </div>


        <button onclick="openLetter()">
            Open💌
        </button>


        <div id="letter">

            {{ message }}

            <div class="signature">
                Sincerely
            </div>

        </div>


        <div class="footer">
            Made for You
        </div>

    </div>


    <script>

        function openLetter() {

            const letter =
                document.getElementById("letter");

            letter.style.display = "block";

            window.scrollTo({
                top: document.body.scrollHeight,
                behavior: "smooth"
            });

        }

    </script>

</body>

</html>
"""


@app.route("/")
def home():
    return render_template_string(
        HTML,
        message=MESSAGE
    )

import os

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )