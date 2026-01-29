import { 
    auth, db, onAuthStateChanged, collection, getDocs, query, where, addDoc, serverTimestamp 
} from "./firebase-config.js";

let questions = [];
let currentQuestionIndex = 0;
let score = 0;
let timer;
let timeLeft = 10;
let currentUser = null;

const questionEl = document.getElementById('question');
const optionsEl = document.getElementById('options');
const nextBtn = document.getElementById('next-btn');
const progressEl = document.getElementById('progress');
const timerEl = document.getElementById('timer');

// Get category from URL
const urlParams = new URLSearchParams(window.location.search);
const currentCategory = urlParams.get('category') || 'Python';

onAuthStateChanged(auth, (user) => {
    if (user) {
        currentUser = user;
        startQuiz();
    } else {
        window.location.href = '/login';
    }
});

async function startQuiz() {
    try {
        // Fetch questions from Firestore
        const q = query(collection(db, "questions"), where("category", "==", currentCategory));
        const querySnapshot = await getDocs(q);
        
        querySnapshot.forEach((doc) => {
            questions.push({ id: doc.id, ...doc.data() });
        });

        // Shuffle questions
        questions.sort(() => Math.random() - 0.5);
        questions = questions.slice(0, 5); // Limit to 5

        if (questions.length === 0) {
            questionEl.innerText = `No questions found for ${currentCategory}. Ask Admin to add some!`;
            return;
        }
        showQuestion();
    } catch (error) {
        console.error('Error:', error);
        questionEl.innerText = 'Error loading questions.';
    }
}

function showQuestion() {
    resetState();
    const q = questions[currentQuestionIndex];
    questionEl.innerText = `${currentQuestionIndex + 1}. ${q.question}`;
    
    const progress = (currentQuestionIndex / questions.length) * 100;
    progressEl.style.width = `${progress}%`;

    const options = {
        a: q.option_a,
        b: q.option_b,
        c: q.option_c,
        d: q.option_d
    };

    Object.entries(options).forEach(([key, value]) => {
        const button = document.createElement('button');
        button.innerText = value;
        button.classList.add('option-btn');
        button.dataset.key = key;
        button.addEventListener('click', selectAnswer);
        optionsEl.appendChild(button);
    });

    startTimer();
}

function resetState() {
    clearInterval(timer);
    nextBtn.style.display = 'none';
    while (optionsEl.firstChild) optionsEl.removeChild(optionsEl.firstChild);
    timeLeft = 10;
    timerEl.innerText = `Time Remaining: ${timeLeft}s`;
}

function startTimer() {
    timer = setInterval(() => {
        timeLeft--;
        timerEl.innerText = `Time Remaining: ${timeLeft}s`;
        if (timeLeft <= 0) handleTimeout();
    }, 1000);
}

function handleTimeout() {
    clearInterval(timer);
    Array.from(optionsEl.children).forEach(btn => {
        btn.disabled = true;
        if (btn.dataset.key === questions[currentQuestionIndex].correct_answer) {
            btn.style.backgroundColor = 'var(--success)';
        }
    });
    nextBtn.style.display = 'block';
}

function selectAnswer(e) {
    clearInterval(timer);
    const selectedBtn = e.target;
    const correct = questions[currentQuestionIndex].correct_answer;
    
    Array.from(optionsEl.children).forEach(btn => {
        btn.disabled = true;
        if (btn.dataset.key === correct) {
            btn.style.backgroundColor = 'var(--success)';
            btn.style.color = 'white';
        }
    });

    if (selectedBtn.dataset.key === correct) {
        score++;
        selectedBtn.classList.add('selected');
    } else {
        selectedBtn.style.backgroundColor = 'var(--danger)';
        selectedBtn.style.color = 'white';
    }
    nextBtn.style.display = 'block';
}

nextBtn.addEventListener('click', async () => {
    currentQuestionIndex++;
    if (currentQuestionIndex < questions.length) {
        showQuestion();
    } else {
        // Save Score to Firestore
        await addDoc(collection(db, "scores"), {
            userId: currentUser.uid,
            userName: currentUser.displayName,
            category: currentCategory,
            score: score,
            total: questions.length,
            timestamp: serverTimestamp()
        });
        window.location.href = `/result?score=${score}&total=${questions.length}&category=${currentCategory}`;
    }
});
