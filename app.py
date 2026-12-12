import streamlit as st

st.title('SkillUp Kampala')
st.subheader('your Admission Assistant')
st.write('Welcome! Ask me anything about SkillUp Kampala.')
question = st.text_input('what would you like to know about SkillUp Kampala?')

if question:
  q = question.lower ()
  if 'course' in q:
     st.write('SkillUp  Kampala offers digital and vocational training courses.')
  elif 'funded' in q or 'fees' in q:
     st.write('SkillUp Kampala offers fully funded training programmes.')
  elif 'duration' in q or 'months' in q:
      st.write('The training programme lasts three months.')
  elif 'admission' in q or 'requirements' in q:
      st.write('For current admission dates and entry requirements, please contact the SkillUp Kampala admission team.')
  elif 'vocational' in q or 'tailoring' in q or 'hairdressing' in q:
      st.write('vocational courses include Shoemaking, Fashion and Design, Hairdressing and Tailoring.')
  else:
     st.write('sorry,i don't understand that question yet. please ask about courses, funding, duration or admissions.')
