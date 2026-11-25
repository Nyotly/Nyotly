"""NYOTLY master occasion taxonomy (approved by founder, 25 Nov 2026).

Single source for the initial database seed. After seeding, the catalogue is
managed in the admin screen; this file is not read by the website.
Rules followed: names exactly as approved; identical names across categories are
ONE occasion linked to several categories; similar-but-different names stay
separate and are listed in FLAGGED for review.
"""

# slug, name, description, icon (24px line-icon path), featured
CATEGORIES = [
  ('wedding', 'Marriage & Wedding', 'Invitations for every wedding tradition and function — from Roka and Haldi to the Pheras, Nikah, Anand Karaj and Reception.', 'M9 9.5a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM15 9.5a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM10 6l2-2.5L14 6l-2 2z', True),
  ('birthday', 'Birthday', 'First birthdays, milestone birthdays, surprise parties and everything in between.', 'M4 12h16v8H4zM4 15.5c2 1.5 4 1.5 6 0s4-1.5 6 0 3 1.2 4 .5M8 12V9M12 12V9M16 12V9M8 7.5c.6-.6.6-1.4 0-2-.6.6-.6 1.4 0 2zM12 7.5c.6-.6.6-1.4 0-2-.6.6-.6 1.4 0 2zM16 7.5c.6-.6.6-1.4 0-2-.6.6-.6 1.4 0 2z', True),
  ('housewarming', 'Housewarming & New Beginnings', 'Griha Pravesh, new homes, new offices and shop openings.', 'M3 11.5 12 4l9 7.5M5.5 9.5V20h13V9.5M10 20v-5h4v5', True),
  ('festivals', 'Festivals & Celebrations', 'Diwali, Ganesh Chaturthi, Navratri, Holi, Onam and India’s many festivals.', 'M3.5 14h17c0 3-3.8 5.5-8.5 5.5S3.5 17 3.5 14zM12 11.5c-1.5-1.3-1.5-3.2 0-5.5 1.5 2.3 1.5 4.2 0 5.5z', True),
  ('puja', 'Puja & Religious Ceremonies', 'Pujas, kathas, paths, havans, jagrans and satsangs.', 'M12 6c2 2.4 2 5.4 0 8-2-2.6-2-5.6 0-8zM12 14c-3-1-5.5-3.6-6-7 3.5.4 5.6 3.3 6 7zM12 14c3-1 5.5-3.6 6-7-3.5.4-5.6 3.3-6 7zM4 15c2.5 2.6 5.2 3.5 8 3.5s5.5-.9 8-3.5', True),
  ('baby', 'Baby & Children Celebrations', 'Godh Bharai, baby showers, naming ceremonies, Annaprashan and Mundan.', 'M8.5 6a2.5 3.5 0 1 0 0 7 2.5 3.5 0 0 0 0-7zM15.5 9a2.5 3.5 0 1 0 0 7 2.5 3.5 0 0 0 0-7zM6 4.5h.01M8 3.5h.01M10.5 4h.01M13 7h.01M15 6h.01M17.5 6.5h.01', True),
  ('engagement', 'Engagement & Relationships', 'Proposals, ring ceremonies, Roka, Sagai and celebrations of love.', 'M6 4h12l3 5-9 11L3 9zM3 9h18M9 4l3 16M15 4l-3 16M6 4l3 5M18 4l-3 5', True),
  ('anniversary', 'Anniversary & Family Milestones', 'Wedding anniversaries, jubilees and family reunions.', 'M6 3.5h4l-.4 4.6a1.6 1.6 0 0 1-3.2 0zM8 9.7V19M6 19h4M14 3.5h4l-.4 4.6a1.6 1.6 0 0 1-3.2 0zM16 9.7V19M14 19h4', False),
  ('corporate', 'Corporate & Professional', 'Launches, conferences, award nights, annual functions and farewells.', 'M3.5 8h17v11.5h-17zM9 8V5.5h6V8M3.5 13h17', True),
  ('parties', 'Parties & Social Gatherings', 'House parties, kitty parties, game nights and get-togethers.', 'M12 3.5c3 0 5 2.4 5 5.3 0 3.4-2.6 5.7-5 6.7-2.4-1-5-3.3-5-6.7 0-2.9 2-5.3 5-5.3zM12 15.5v5M10.5 20.5h3', False),
  ('education', 'Education & Achievements', 'Annual days, convocations, reunions, sports days and award ceremonies.', 'M2.5 9 12 4.5 21.5 9 12 13.5zM6 11v4.5c1.8 1.6 3.8 2.5 6 2.5s4.2-.9 6-2.5V11M21.5 9v5', False),
  ('religions-international', 'Other Religions & International', 'Eid, Christmas, Gurpurab, Mahavir Jayanti, Vesak and global celebrations.', 'M12 3.5a8.5 8.5 0 1 0 0 17 8.5 8.5 0 0 0 0-17zM3.5 12h17M12 3.5c2.4 2.3 3.6 5.1 3.6 8.5s-1.2 6.2-3.6 8.5c-2.4-2.3-3.6-5.1-3.6-8.5s1.2-6.2 3.6-8.5z', False),
  ('personal', 'Personal & Special Occasions', 'Retirements, welcome-homes, achievements, memorials and community events.', 'M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8L3.5 9.7l5.9-.9z', False),
]

# Child categories (parent slug, slug, name)
SUBCATEGORIES = [
  ('religions-international', 'islamic', 'Islamic'),
  ('religions-international', 'christian', 'Christian'),
  ('religions-international', 'sikh', 'Sikh'),
  ('religions-international', 'jain', 'Jain'),
  ('religions-international', 'buddhist', 'Buddhist'),
  ('religions-international', 'international', 'International'),
]

# category slug -> occasions (exact approved names, in approved order)
OCCASIONS = {
  'wedding': ['Wedding Celebration'],   # umbrella occasion that the wedding functions belong to (templates link here)
  'birthday': ['Kids Birthday', 'Adult Birthday', 'First Birthday', 'Milestone Birthday', 'Surprise Birthday', 'Theme Birthday', 'Birthday Dinner', 'Birthday Party'],
  'housewarming': ['Griha Pravesh', 'Vastu Shanti', 'Griha Shanti', 'Satyanarayan Puja', 'New Home Celebration', 'New Apartment Celebration', 'New Office Opening', 'Shop Opening', 'Business Inauguration', 'Office Launch', 'Renovated Home Celebration'],
  'festivals': ['Ganesh Chaturthi', 'Diwali', 'Lakshmi Puja', 'Navratri', 'Garba', 'Dandiya', 'Durga Puja', 'Dussehra', 'Holi', 'Janmashtami', 'Dahi Handi', 'Ram Navami', 'Mahashivratri', 'Makar Sankranti', 'Pongal', 'Onam', 'Baisakhi', 'Chhath Puja', 'Raksha Bandhan', 'Bhai Dooj', 'Karwa Chauth', 'Teej', 'Akshaya Tritiya', 'Guru Purnima', 'Vasant Panchami'],
  'puja': ['Ganesh Puja', 'Satyanarayan Katha', 'Sundarkand Path', 'Akhand Ramayan Path', 'Bhagwat Katha', 'Mata Ki Chowki', 'Jagran', 'Rudrabhishek', 'Navchandi Yagna', 'Havan', 'Vastu Puja', 'Grah Shanti', 'Saraswati Puja', 'Lakshmi Puja', 'Durga Puja', 'Kuldevi Puja', 'Temple Pran Pratishtha', 'Temple Anniversary', 'Satsang', 'Bhajan Sandhya', 'Kirtan'],
  'baby': ['Pregnancy Announcement', 'Baby Announcement', 'Godh Bharai', 'Baby Shower', 'Seemantham', 'Valaikappu', 'Dohale Jevan', 'Naamkaran', 'Naming Ceremony', 'Cradle Ceremony', 'Jatakarma', 'Annaprashan', 'Mundan', 'First Haircut', 'Baby Welcome Party', 'First Birthday'],
  'engagement': ['Proposal Celebration', 'Engagement', 'Ring Ceremony', 'Roka', 'Sagai', 'Bridal Shower', 'Bachelor Party', 'Bachelorette Party', 'Couple Celebration', 'Valentine’s Day Celebration', 'Vow Renewal'],
  'anniversary': ['Wedding Anniversary', 'Silver Jubilee', 'Golden Jubilee', 'Diamond Jubilee', 'Parents’ Anniversary', 'Grandparents’ Anniversary', 'Family Reunion', 'Family Get-together'],
  'corporate': ['Business Launch', 'Product Launch', 'Company Anniversary', 'Office Inauguration', 'Corporate Party', 'Annual Function', 'Annual General Meeting', 'Conference', 'Seminar', 'Workshop', 'Networking Event', 'Award Ceremony', 'Employee Appreciation', 'Retirement Party', 'Farewell Party', 'Store Launch', 'Exhibition'],
  'parties': ['House Party', 'Cocktail Party', 'Dinner Party', 'Pool Party', 'Garden Party', 'Theme Party', 'Kitty Party', 'Get-together', 'Reunion Party', 'Friends Gathering', 'Family Gathering', 'Game Night', 'Music Night', 'Dance Party', 'Welcome Party', 'Graduation Party'],
  'education': ['School Annual Day', 'College Fest', 'Graduation Ceremony', 'Convocation', 'School Reunion', 'College Reunion', 'Academic Achievement Celebration', 'Award Ceremony', 'Sports Day', 'Competition', 'Farewell', 'Freshers Party', 'Teachers’ Day', 'Children’s Day'],
  'islamic': ['Eid al-Fitr', 'Eid al-Adha', 'Ramadan Iftar', 'Milad-un-Nabi', 'Aqiqah', 'Nikah', 'Walima'],
  'christian': ['Christmas', 'Easter', 'Baptism', 'Christening', 'First Holy Communion', 'Confirmation', 'Church Anniversary', 'Thanksgiving Gathering'],
  'sikh': ['Gurpurab', 'Nagar Kirtan', 'Akhand Path', 'Anand Karaj'],
  'jain': ['Mahavir Jayanti', 'Paryushan', 'Samvatsari', 'Jain Diksha'],
  'buddhist': ['Buddha Purnima', 'Vesak', 'Buddhist Ceremonies'],
  'international': ['New Year’s Eve', 'Halloween', 'Thanksgiving', 'Hanukkah', 'Lunar New Year', 'Mother’s Day', 'Father’s Day', 'International Women’s Day', 'Pride Celebrations'],
  'personal': ['Retirement', 'Farewell', 'Welcome Home', 'Achievement Celebration', 'Award Celebration', 'Surprise Party', 'Memorial Gathering', 'Celebration of Life', 'Community Gathering', 'Charity Event', 'Fundraising Event', 'Cultural Programme', 'Art Exhibition', 'Music Concert'],
}

# Wedding occasions & functions (also linked to the Marriage & Wedding category)
WEDDING_FUNCTIONS = ['Save the Date', 'Roka', 'Engagement / Sagai', 'Tilak', 'Haldi', 'Mehendi', 'Sangeet', 'Mandap Ceremony', 'Baraat', 'Wedding Ceremony', 'Pheras', 'Nikah', 'Anand Karaj', 'Church Wedding', 'Reception', 'Vidaai', 'Wedding After Party', 'Bridal Shower', 'Bachelor Party', 'Bachelorette Party', 'Rehearsal Dinner', 'Vow Renewal']

# Traditions: slug, name, group, parent slug, languages (only where certain)
TRADITIONS = [
  ('maithil', 'Maithil', 'regional', None, ['Maithili']),
  ('marathi', 'Marathi', 'regional', None, ['Marathi']),
  ('punjabi', 'Punjabi', 'regional', None, ['Punjabi']),
  ('bengali', 'Bengali', 'regional', None, ['Bengali']),
  ('gujarati', 'Gujarati', 'regional', None, ['Gujarati']),
  ('rajasthani', 'Rajasthani', 'regional', None, ['Rajasthani', 'Hindi']),
  ('south-indian', 'South Indian', 'regional', None, []),
  ('tamil', 'Tamil', 'regional', 'south-indian', ['Tamil']),
  ('telugu', 'Telugu', 'regional', 'south-indian', ['Telugu']),
  ('kannada', 'Kannada', 'regional', 'south-indian', ['Kannada']),
  ('malayalam', 'Malayalam', 'regional', 'south-indian', ['Malayalam']),
  ('kashmiri', 'Kashmiri', 'regional', None, ['Kashmiri']),
  ('assamese', 'Assamese', 'regional', None, ['Assamese']),
  ('odia', 'Odia', 'regional', None, ['Odia']),
  ('awadhi', 'Awadhi', 'regional', None, ['Awadhi', 'Hindi']),
  ('bhojpuri', 'Bhojpuri', 'regional', None, ['Bhojpuri', 'Hindi']),
  ('muslim', 'Muslim', 'religious', None, []),
  ('sikh', 'Sikh', 'religious', None, []),
  ('christian', 'Christian', 'religious', None, []),
  ('jain', 'Jain', 'religious', None, []),
  ('buddhist', 'Buddhist', 'religious', None, []),
  ('interfaith', 'Interfaith', 'other', None, []),
  ('international-western', 'International / Western', 'other', None, ['English']),
]

# Function <-> tradition links. 'confirmed' = shown to customers; 'needs_review' = admin must confirm.
TRADITION_LINKS = [
  ('nikah', 'muslim', 'confirmed'),
  ('anand-karaj', 'sikh', 'confirmed'),
  ('church-wedding', 'christian', 'confirmed'),
  ('walima', 'muslim', 'confirmed'),
] + [('pheras', t, 'needs_review') for t in ['maithil', 'gujarati', 'rajasthani', 'awadhi', 'bhojpuri', 'punjabi', 'jain']]

# Alternative spellings / well-known regional names (conservative — admins can add more)
ALIASES = {
  'mehendi': ['Mehndi', 'Mehandi'], 'sangeet': ['Sangeeth'], 'haldi': ['Haldi Ceremony'], 'baraat': ['Barat'], 'vidaai': ['Vidai', 'Bidaai'],
  'pheras': ['Phere', 'Saat Phere'], 'roka': ['Rokka'], 'sagai': ['Sagaai'], 'tilak': ['Tilak Ceremony'],
  'griha-pravesh': ['Grih Pravesh', 'Graha Pravesh', 'Gruhapravesam', 'Housewarming'],
  'naamkaran': ['Namkaran', 'Namakarana'], 'annaprashan': ['Annaprashana', 'Mukhe Bhaat', 'Choroonu'], 'mundan': ['Chudakarana'],
  'godh-bharai': ['Godbharai'], 'ganesh-chaturthi': ['Ganeshotsav', 'Vinayaka Chaturthi'], 'diwali': ['Deepavali'],
  'navratri': ['Navaratri'], 'dussehra': ['Vijayadashami', 'Dasara'], 'janmashtami': ['Krishna Janmashtami', 'Gokulashtami'],
  'mahashivratri': ['Maha Shivaratri'], 'baisakhi': ['Vaisakhi'], 'raksha-bandhan': ['Rakhi'], 'chhath-puja': ['Chhath'],
  'durga-puja': ['Durga Pujo'], 'eid-al-fitr': ['Eid ul-Fitr', 'Meethi Eid'], 'eid-al-adha': ['Eid ul-Adha', 'Bakrid'],
  'gurpurab': ['Gurpurb', 'Guru Nanak Jayanti'], 'vesak': ['Vesakha'], 'buddha-purnima': ['Buddha Jayanti'],
  'satyanarayan-katha': ['Satyanarayan Puja'], 'satyanarayan-puja': ['Satyanarayan Katha'],
  'grah-shanti': ['Griha Shanti', 'Graha Shanti'], 'griha-shanti': ['Grah Shanti', 'Graha Shanti'],
  'kitty-party': ['Kitty'], 'new-years-eve': ['New Year Party'],
}

# Templates -> occasions
TEMPLATE_OCCASIONS = [('royal-burgundy-wedding-001', 'wedding-celebration')]

FLAGGED = [
  '"Engagement / Sagai" (wedding function) is kept separate from "Engagement" and "Sagai" (Engagement & Relationships) — confirm whether they should be one.',
  '"Griha Shanti" (Housewarming) and "Grah Shanti" (Puja) are separate entries linked as alternative spellings — confirm whether they are the same occasion.',
  '"Satyanarayan Puja" (Housewarming) and "Satyanarayan Katha" (Puja) are separate entries linked as alternative names — confirm.',
  '"Vastu Shanti" (Housewarming) and "Vastu Puja" (Puja) are separate entries — confirm.',
  'Pheras are linked to Maithil, Gujarati, Rajasthani, Awadhi, Bhojpuri, Punjabi and Jain as NEEDS REVIEW (not shown to customers until confirmed). Punjabi weddings may follow Hindu (pheras) or Sikh (Anand Karaj) customs.',
  'No other wedding function is tied to a tradition yet; the Wedding Finder shows them as "general functions" until you link them in the admin screen.',
  'Languages are set only for regional traditions; religious and interfaith traditions have no language set.',
  '"Wedding Celebration" is an umbrella occasion added so wedding designs and the wedding functions have a common parent. It is not in the approved list — rename or hide it in admin if you prefer.',
]
