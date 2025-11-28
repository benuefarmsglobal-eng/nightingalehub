const video = document.getElementById('video-bg')
const questionElement = document.getElementById('question');
const answerElement = document.getElementById('answer');
const submitButton = document.getElementById('submit');
const questions = [
    'what is your name?',
    'who are you?',
    'state your age:',
    'male or female:',
    'married or single:',
    'one hobby:',
];
let currentQuestion = 0;

function displayQuestion() {
    questionElement.textContent = questions[currentQuestion];
    

}

 displayQuestion();
 
submitButton.addEventListener('click', () => {
    video.play();
    
    currentQuestion = (currentQuestion+1)%questions.length;

    
    
     
         
        console.log('question no:',currentQuestion,'answer:', answerElement.value);
        
        if (currentQuestion >=(currentQuestion+1)%questions.length){
            questionElement.textContent = 'info. taken success';
            answerElement.style.display='none';
            submitButton.style.display='none';
            
            questionElement.innerHTML+='<br><a href="/register/"><span id="span1"> click -to- proceed</span></a>';
        }else{
            
        displayQuestion();
        answerElement.value = '';
        }
        
        
    } );
    


    

