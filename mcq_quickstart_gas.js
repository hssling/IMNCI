/**
 * Google Apps Script to generate an IMNCI MCQ Quiz Form automatically.
 * Usage:
 * 1. Open https://script.google.com, create new project.
 * 2. Paste this script, save, and run createImnciQuiz() with Form & Drive scopes authorized.
 * 3. A Google Form (quiz mode) and linked response sheet will be created in your Drive.
 */
function createImnciQuiz() {
  const quiz = FormApp.create('IMNCI Competency Check');
  quiz.setIsQuiz(true)
      .setDescription('10-question MCQ covering IMNCI foundations, assessment, treatment, referral, and SDL tasks.')
      .setConfirmationMessage('Thank you! Review your score and revisit Student Notes as needed.');

  const questions = [
    {title: 'Primary aim of IMNCI?', choices: [
      'Scale tertiary pediatric ICUs',
      'Reduce under-5 mortality via integrated assessment/treatment/community practices',
      'Limit care to NICU settings',
      'Focus on adult conditions'
    ], answer: 1},
    {title: 'General danger sign requiring Red classification', choices: [
      'Low-grade fever',
      'Not able to drink/breastfeed',
      'Ear pain',
      'Rash only'
    ], answer: 1},
    {title: 'Fast breathing cut-off (2–12 months)', choices: [
      '≥30 breaths/min', '≥40 breaths/min', '≥50 breaths/min', '≥60 breaths/min'
    ], answer: 2},
    {title: 'Classification for sunken eyes + eager drinking + slow skin pinch', choices: [
      'Severe dehydration', 'No dehydration', 'Some dehydration', 'Persistent diarrhea'
    ], answer: 2},
    {title: 'First-line drug for outpatient pneumonia', choices: [
      'Oral amoxicillin weight-based dosing',
      'IV ceftriaxone single dose',
      'Paracetamol alone',
      'No drug, refer all'
    ], answer: 0},
    {title: 'Zinc dose for 10-month-old with diarrhea', choices: [
      '5 mg x 5 days', '10 mg x 10 days', '20 mg x 14 days', '30 mg once'
    ], answer: 2},
    {title: 'Essential referral note component', choices: [
      'Vehicle number', 'Treatments already given', 'Courier tracking ID', 'Staff lunch preference'
    ], answer: 1},
    {title: 'Neonatal stabilization during referral', choices: [
      'Immediate bath', 'Skin-to-skin + warm transport', 'Cooling under fan', 'No action'
    ], answer: 1},
    {title: 'Facility-level IMNCI quality indicator', choices: [
      'Number of beds', 'Red-case referral completion rate', 'Total staff count', 'Annual utility bill'
    ], answer: 1},
    {title: 'Required element of SDL improvement pitch', choices: [
      'Must depend on donor funding', 'SMART objective + monitoring indicator', 'Skip data analysis', 'Ignore community context'
    ], answer: 1}
  ];

  questions.forEach((q) => {
    const item = quiz.addMultipleChoiceItem();
    item.setTitle(q.title)
        .setChoices(q.choices.map((choice, idx) => item.createChoice(choice, idx === q.answer)))
        .setRequired(true)
        .setPoints(1);
  });

  const sheet = quiz.createResponseDestination(FormApp.DestinationType.SPREADSHEET);
  Logger.log('Form created: ' + quiz.getEditUrl());
  Logger.log('Responses sheet: ' + sheet.getUrl());
}
