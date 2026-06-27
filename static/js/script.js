// SCORE ANIMATION

const counter = document.getElementById("scoreCounter");

if (counter) {

    let count = 0;

    let interval = setInterval(() => {

        count++;

        counter.innerText = count;

        if (count >= finalScore) {

            clearInterval(interval);

        }

    }, 150);

}

// TIMER

const timer = document.getElementById("timer");

if (timer) {

    let minutes = 15;
    let seconds = 0;

    const countdown = setInterval(() => {

        if (seconds === 0) {

            if (minutes === 0) {

                clearInterval(countdown);

                alert("Time Up!");

                document.getElementById("examForm").submit();

                return;
            }

            minutes--;
            seconds = 59;

        } else {

            seconds--;

        }

        timer.innerText =
            `${minutes}:${seconds.toString().padStart(2,'0')}`;

    }, 1000);

}

// BUTTON HOVER EFFECT

document.querySelectorAll(".btn").forEach(btn => {

    btn.addEventListener("mouseenter", () => {

        btn.style.transform = "scale(1.05)";

    });

    btn.addEventListener("mouseleave", () => {

        btn.style.transform = "scale(1)";

    });

});