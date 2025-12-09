from django.shortcuts import render

# Question class
class Questions:
    def __init__(self, que, a, b, c, d, correct, explanation):
        self.que = que
        self.a = a
        self.b = b
        self.c = c
        self.d = d
        self.correct = correct  # answer: 'a', 'b', 'c', 'd'
        self.explanation = explanation


def testpaper(request):
    questions = [
        Questions(
            "निम्न में से कौन एककोशिकीय जीव है?",
            "(a) स्पाइरोगाइरा", "(b) अमीबा", "(c) मानव", "(d) धरती का कीड़ा",
            "b",
            "अमीबा एक पूर्ण जीव है जिसमें सभी जीवन क्रियाएँ एक ही कोशिका द्वारा की जाती हैं।"
        ),

        Questions(
            "बहुकोशिकीय जीवों की विशेषता है—",
            "(a) सभी कोशिकाएँ समान कार्य करती हैं", "(b) कोशिकाओं का विभेदन होता है", 
            "(c) कोशिकाएँ स्वतंत्र जीवन जीती हैं", "(d) कोशिकाओं में नाभिक नहीं होता",
            "b",
            "बहुकोशिकीय जीवों में कोशिकाएँ विभिन्न कार्यों हेतु विशिष्ट हो जाती हैं।"
        ),

        Questions(
            "प्रोकैरियोटिक कोशिकाओं में कौन अनुपस्थित होता है?",
            "(a) DNA", "(b) राइबोसोम", "(c) नाभिकीय झिल्ली", "(d) कोशिका झिल्ली",
            "c",
            "प्रोकैरियोटिक जीवों में झिल्ली-बद्ध नाभिक नहीं होता, DNA न्यूक्लियोइड में पाया जाता है।"
        ),

        Questions(
            "यूकेरियोटिक कोशिका में विशेषता है—",
            "(a) 70S राइबोसोम", "(b) बिना-झिल्ली नाभिक", "(c) झिल्ली-बद्ध कोशिकांग", "(d) पेप्टीडोग्लाइकन भित्ति",
            "c",
            "यूकेरियोटिक कोशिकाओं में mitochondria, ER, Golgi, nucleus जैसे membrane-bound organelles होते हैं।"
        ),

        Questions(
            "एककोशिकीय जीवों की विशेषता क्या है?",
            "(a) कोशिकाओं में विभेदन होता है", "(b) एक कोशिका सभी जीवन क्रियाएँ करती है",
            "(c) कोशिकाएँ उत्तक बनाती हैं", "(d) बहु-अंग प्रणाली मौजूद होती है",
            "b",
            "Unicellular organisms जैसे Amoeba, Paramecium पूर्ण जीव हैं।"
        ),

        Questions(
            "बैक्टीरिया में कौन-सा कोशिकांग अनुपस्थित होता है?",
            "(a) राइबोसोम", "(b) प्लाज्मा झिल्ली", "(c) माइटोकॉण्ड्रिया", "(d) DNA",
            "c",
            "प्रोकैरियोट्स में mitochondria, ER जैसे झिल्ली-बद्ध ऑर्गेनेल नहीं होते।"
        ),

        Questions(
            "यूकेरियोट तथा प्रोकैरियोट में सामान्य क्या है?",
            "(a) नाभिक", "(b) राइबोसोम", "(c) माइटोकॉण्ड्रिया", "(d) गोल्जी तंत्र",
            "b",
            "राइबोसोम दोनों प्रकार की कोशिकाओं में पाए जाते हैं (70S/80S भिन्नता के साथ)।"
        ),

        Questions(
            "बहुकोशिकीय जीवों में कौन-सा सही है?",
            "(a) सभी कोशिकाएँ स्वतंत्र होती हैं", "(b) कार्यों का विभेदन होता है",
            "(c) नाभिक नहीं होता", "(d) सभी में क्लोरोफिल होता है",
            "b",
            "Multicellular organisms में specialization और division of labour होता है।"
        ),

        Questions(
            "Assertion (A): सभी प्रोकैरियोटिक कोशिकाओं में न्यूक्लियस नहीं होता।\nReason (R): प्रोकैरियोटिक कोशिकाओं में DNA झिल्ली से घिरा नहीं होता।",
            "(a) A और R दोनों सही हैं तथा R, A की सही व्याख्या है।",
            "(b) A और R दोनों सही हैं, पर R, A की सही व्याख्या नहीं है।",
            "(c) A सही है पर R गलत है।",
            "(d) A गलत है पर R सही है।",
            "a",
            "प्रोकैरियोटिक कोशिकाओं में true nucleus नहीं होता और DNA nucleoid में बिना nuclear membrane के पाया जाता है।"
        ),
    ]

    from django.shortcuts import render

# Question class
class Questions:
    def __init__(self, que, a, b, c, d, correct, explanation):
        self.que = que
        self.a = a
        self.b = b
        self.c = c
        self.d = d
        self.correct = correct
        self.explanation = explanation


def testpaper(request):

    questions = [
        Questions(
            "निम्न में से कौन एककोशिकीय जीव है?",
            "(a) स्पाइरोगाइरा", "(b) अमीबा", "(c) मानव", "(d) धरती का कीड़ा",
            "b",
            "अमीबा एक पूर्ण जीव है जिसमें सभी जीवन क्रियाएँ एक ही कोशिका द्वारा की जाती हैं।"
        ),

        Questions(
            "बहुकोशिकीय जीवों की विशेषता है—",
            "(a) सभी कोशिकाएँ समान कार्य करती हैं", "(b) कोशिकाओं का विभेदन होता है", 
            "(c) कोशिकाएँ स्वतंत्र जीवन जीती हैं", "(d) कोशिकाओं में नाभिक नहीं होता",
            "b",
            "बहुकोशिकीय जीवों में कोशिकाएँ विभिन्न कार्यों हेतु विशिष्ट हो जाती हैं।"
        ),

        Questions(
            "प्रोकैरियोटिक कोशिकाओं में कौन अनुपस्थित होता है?",
            "(a) DNA", "(b) राइबोसोम", "(c) नाभिकीय झिल्ली", "(d) कोशिका झिल्ली",
            "c",
            "प्रोकैरियोटिक जीवों में झिल्ली-बद्ध नाभिक नहीं होता, DNA न्यूक्लियोइड में पाया जाता है।"
        ),

        
        Questions(
            "यूकेरियोटिक कोशिका में विशेषता है—",
            "(a) 70S राइबोसोम", "(b) बिना-झिल्ली नाभिक", "(c) झिल्ली-बद्ध कोशिकांग", "(d) पेप्टीडोग्लाइकन भित्ति",
            "c",
            "यूकेरियोटिक कोशिकाओं में mitochondria, ER, Golgi, nucleus जैसे membrane-bound organelles होते हैं।"
        ),

        Questions(
            "एककोशिकीय जीवों की विशेषता क्या है?",
            "(a) कोशिकाओं में विभेदन होता है", "(b) एक कोशिका सभी जीवन क्रियाएँ करती है",
            "(c) कोशिकाएँ उत्तक बनाती हैं", "(d) बहु-अंग प्रणाली मौजूद होती है",
            "b",
            "Unicellular organisms जैसे Amoeba, Paramecium पूर्ण जीव हैं।"
        ),

        Questions(
            "बैक्टीरिया में कौन-सा कोशिकांग अनुपस्थित होता है?",
            "(a) राइबोसोम", "(b) प्लाज्मा झिल्ली", "(c) माइटोकॉण्ड्रिया", "(d) DNA",
            "c",
            "प्रोकैरियोट्स में mitochondria, ER जैसे झिल्ली-बद्ध ऑर्गेनेल नहीं होते।"
        ),

        Questions(
            "यूकेरियोट तथा प्रोकैरियोट में सामान्य क्या है?",
            "(a) नाभिक", "(b) राइबोसोम", "(c) माइटोकॉण्ड्रिया", "(d) गोल्जी तंत्र",
            "b",
            "राइबोसोम दोनों प्रकार की कोशिकाओं में पाए जाते हैं (70S/80S भिन्नता के साथ)।"
        ),

        Questions(
            "बहुकोशिकीय जीवों में कौन-सा सही है?",
            "(a) सभी कोशिकाएँ स्वतंत्र होती हैं", "(b) कार्यों का विभेदन होता है",
            "(c) नाभिक नहीं होता", "(d) सभी में क्लोरोफिल होता है",
            "b",
            "Multicellular organisms में specialization और division of labour होता है।"
        ),

        Questions(
            "Assertion (A): सभी प्रोकैरियोटिक कोशिकाओं में न्यूक्लियस नहीं होता।\nReason (R): प्रोकैरियोटिक कोशिकाओं में DNA झिल्ली से घिरा नहीं होता।",
            "(a) A और R दोनों सही हैं तथा R, A की सही व्याख्या है।",
            "(b) A और R दोनों सही हैं, पर R, A की सही व्याख्या नहीं है।",
            "(c) A सही है पर R गलत है।",
            "(d) A गलत है पर R सही है।",
            "a",
            "प्रोकैरियोटिक कोशिकाओं में true nucleus नहीं होता और DNA nucleoid में बिना nuclear membrane के पाया जाता है।"
        ),
    ]

    # =============== POST REQUEST (After Submit) ===============
    if request.method == "POST":

        score = 0
        detailed_result = []

        for i, q in enumerate(questions, 1):
            selected_option = request.POST.get(f'option{i}')

            if selected_option == q.correct:
                score += 1

            detailed_result.append({
                'question': q.que,
                'options': [q.a, q.b, q.c, q.d],
                'correct': q.correct,
                'selected': selected_option,
                'explanation': q.explanation
            })

        total = len(questions)
        percentage = round((score / total) * 100, 1)
        wrong_percentage = 100 - percentage

        # Send values to template
        context = {
            'score': score,
            'total': total,
            'percentage': percentage,
            'wrong_percentage': wrong_percentage,
            'result': detailed_result
        }

        return render(request, 'result.html', context)

    # =============== GET REQUEST (Show Questions) ===============
    return render(request, 'question.html', {'questions': questions})