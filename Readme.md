# Code Screenshot Evaluation System using a Language-Vision Model

## Situation in the Industry

In schools and software development training programs, instructors often receive screenshots of student code submissions. Reviewing these manually can be time-consuming, especially when there are many students.

A regular image classification system is not enough for this task because the application must understand the actual code shown in the image. The system needs to analyze formatting, indentation, spacing, and readability rather than only identifying objects in the picture.

Because of this, a language-vision model is needed to interpret both the visual layout and the textual content of the code.

---

# Challenges

The application handles several challenges during evaluation:

* Identifying whether the code is written in C, C++, or C#
* Reading code from screenshots with different image qualities
* Evaluating indentation and formatting consistency
* Checking the readability and organization of the code
* Making a grading decision based on multiple evaluation criteria

These tasks require reasoning and text understanding, which cannot be solved using simple image classification alone.

---

# Decision-Making Component

The system uses a language-vision model through Ollama to examine the uploaded code screenshot.

The model evaluates several criteria, including:

* programming language detection
* formatting quality
* code cleanliness
* overall organization

After the analysis, the system assigns:

* a formatting score from 1 to 5
* a cleanliness score from 1 to 5
* a final letter grade from A to F

The grade is determined from the combined evaluation results. The model also provides a short explanation describing why the code received that grade.

---

# System Workflow

1. The user uploads a screenshot of source code.
2. The image is converted into Base64 format.
3. The image and evaluation instructions are sent to the language-vision model.
4. The model analyzes the code structure and formatting.
5. A JSON response is returned containing:

   * detected programming language
   * formatting score
   * cleanliness score
   * assigned grade
   * justification
6. The application displays the final evaluation result to the user.

---

# Technologies Used

* Python
* Ollama
* Language-Vision Model
* JSON-based structured output system

---

# Example Output

IMAGE1 -
{
    "detected_language": "C",
    "formatting_score": 4,
    "cleanliness_score": 3,
    "assigned_grade": "C",
    "justification": "The code exhibits a moderate level of cleanliness and formatting. The indentation is consistent throughout the file, which helps to make the structure of the code clearer. However, there are several areas where additional whitespace could be used to improve readability. For example, in function definitions, the opening brace could be placed on its own line. Additionally, some functions and variables have overly long names that could be simplified. Overall, the code is functional but would benefit from further refinement for better organization and legibility."
}
```
IMAGE2 -

{
    "detected_language": "C++",
    "formatting_score": 3,
    "cleanliness_score": 4,
    "assigned_grade": "B",
    "justification": "The student's code appears to be written in C++ and exhibits a moderate level of formatting and cleanliness. While the use of indentation is consistent throughout, the use of spacing between elements is somewhat inconsistent. Additionally, there are some areas where the code could be better organized to improve readability. The overall layout and structure of the code suggest that it could benefit from additional refinements in terms of naming conventions and variable usage."
}
```