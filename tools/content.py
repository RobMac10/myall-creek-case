"""All words in the Myall Creek case app. Every quotation is from the source named with it."""

TITLE = "Why did Myall Creek end in a trial?"
QUESTION = ("Why did Myall Creek end in a trial and hangings, when so many killings, "
            "including around Bathurst, did not?")
APP_URL = "https://robmac10.github.io/myall-creek-case/"
APP_LABEL = "robmac10.github.io/myall-creek-case"

ACK = ("This investigation acknowledges the Wiradjuri people, on whose Country Bathurst stands, and the "
       "Gamilaraay (Gamilaroi, Kamilaroi) people, including the Wirrayaraay, on whose Country Myall Creek lies. "
       "It honours the Myall Creek Memorial and the committee of Aboriginal and non-Aboriginal people who care for it "
       "(the Myall Creek Memorial Committee, now the Friends of Myall Creek Memorial). "
       "It uses published, cited public records only. It shows no photographs of Aboriginal people and retells no cultural stories. "
       "If something here should be corrected, please tell the teacher who shared this investigation, so the file can be updated.")
ADVISORY = ("Aboriginal and Torres Strait Islander viewers are advised that this resource names people who have died. "
            "It records killings on the frontier. They are named and counted, not described.")

OPENER = [
    ("place", "A library table, a box of photocopies"),
    ("date", "A constructed notebook  ·  not a historical document"),
    ("p", "Two dates are written on the front of the box: 1824 and 1838. Two places: Bathurst, on Wiradjuri Country, and Myall Creek, on Gamilaraay Country. They are about 420 kilometres apart."),
    ("p", "In 1824 the governor put the country west of the Blue Mountains under martial law. He wrote to London that the number of Aboriginal people killed “can only be gathered from conjecture”. A guess."),
    ("p", "In 1838, at Myall Creek, at least 28 Wirrayaraay people were killed. That time there was an investigation, two trials, and seven men were hanged."),
    ("p", "Same colony. Fourteen years apart. One file ends in a guess. The other ends in a courtroom."),
    ("close", "So I am reopening the box. Why did one end in a trial, and not the other?"),
]

AGREED_BATHURST = [
    "Governor Lachlan Macquarie founded Bathurst in 1815, west of the Blue Mountains, on Wiradjuri Country. In the early 1820s colonists and their sheep and cattle spread quickly over the Bathurst plains.",
    "Fighting followed. Stockmen were killed, and Wiradjuri people were killed. In August 1824 five colonists were tried in Sydney for the death of an Aboriginal woman near Bathurst. The Attorney-General told the jury the same law applied to black and white. The jury found the men not guilty.",
    "Eight days later, on 14 August 1824, Governor Sir Thomas Brisbane proclaimed martial law in all the country west of Mount York. Martial law means rule by the army: soldiers and magistrates could act outside the ordinary courts.",
    "Martial law ended on 11 December 1824. Brisbane wrote that seven Europeans had died, and that the number of Aboriginal people killed could only be guessed. Nobody counted. Historians still disagree about how many Wiradjuri people died.",
]
AGREED_MYALL = [
    "Henry Dangar’s cattle station on Myall Creek was on Gamilaraay Country. In the autumn of 1838 a group of Wirrayaraay people, part of the Gamilaraay nation, were camped there at the invitation of the stockmen.",
    "On Sunday 10 June 1838 twelve stockmen rode in. Eleven were convicts or former convicts. The twelfth, John Fleming, had been born in the colony. Governor Gipps later reported that “not less than 28” people “of all ages and both sexes” were killed. The hutkeeper, George Anderson, a convict, did not go with them.",
    "The station superintendent, William Hobbs, reported the killings. Governor Gipps sent police magistrate Edward Denny Day, who arrested eleven of the men. Fleming was never caught.",
    "On 15 November 1838 a jury found the eleven men not guilty. Seven were tried again, before Justice Burton, for the murder of a child, and found guilty on 29 November. They were hanged in Sydney on 18 December 1838. The other four were never tried again.",
    "Earlier in 1838, at Waterloo Creek, mounted police killed Gamilaraay people. No one was charged. The colony’s newspapers were divided, and the Sydney Herald argued against the Myall Creek prosecutions.",
]

Q3 = ["What did they say they saw?", "Could they really have seen it?", "Why might they say it?"]

WITNESSES = [
    dict(
        id="brisbane", name="Sir Thomas Brisbane",
        role="Governor of New South Wales · proclamation of martial law, 14 August 1824, and two letters to Earl Bathurst, 1824",
        img="assets/portraits/brisbane.png",
        alt="Plain silhouette labelled Sir Thomas Brisbane. Not a likeness.",
        cap="Silhouette, not a likeness.",
        intro="The governor who declared martial law, and his own reports to London about what it did.",
        src=("Proclamation of martial law, 14 August 1824; Brisbane to Earl Bathurst, 3 November 1824 and 31 December 1824. "
             "Historical Records of Australia, series I, vol. 11 (1917), pp. 409–411 and 431. Spelling and capitals as printed."),
        link=("https://archive.org/details/historicalrecord00v11aust", "Historical Records of Australia, vol. 11 (Internet Archive)"),
        quotes=[
            "“by Experience, it hath been found that mutual Bloodshed may be stopped by the Use of Arms against the Natives beyond the ordinary Rule of Law in Time of Peace, and for this End Resort to summary Justice has become necessary”",
            "“being always mindful that the Shedding of Blood is only just, where all other Means of Defence or of Peace are exhausted; that Cruelty is never Lawful; and that, when personal Attacks become necessary, the helpless Women and Children are to be spared.”",
            "3 November 1824: “only seven Europeans have lost their lives in the conflict … The number of the former [the Aboriginal people], who have been killed, can only be gathered from conjecture”.",
            "31 December 1824: “during the four Months that Martial Law prevailed, not one outrage was committed under it, neither was a life sacrificed or even Blood spilt.”",
        ],
        short_quote="“The number of the former, who have been killed, can only be gathered from conjecture”",
        could=("He was in Sydney, not at Bathurst. In November he was writing “from private sources of information” while he waited for the commandant’s report. "
               "In December he admitted the numbers who “lost their lives” had not yet been ascertained. Could he know that no blood was spilt?"),
        why=("He had to explain martial law to London. He wrote that he was “apprehensive that the placing of a distant part of the Colony under Martial Law might be misrepresented and improperly understood.” "
             "A governor’s report shows what he wanted London to believe. His own proclamation had allowed force “beyond the ordinary Rule of Law”."),
    ),
    dict(
        id="anderson", name="George Anderson",
        role="Convict hutkeeper at Myall Creek station, assigned to Henry Dangar · evidence at the first trial, 15 November 1838",
        img="assets/portraits/anderson.png",
        alt="Plain silhouette labelled George Anderson. Not a likeness.",
        cap="Silhouette, not a likeness.",
        intro="The convict at the hut who did not ride with the party, and then told the court what he saw.",
        src=("R. v. Kilmeister (No. 1), Supreme Court of New South Wales, 15 November 1838, as reported in the Sydney Gazette, 20 November 1838. "
             "Decisions of the Superior Courts of New South Wales, 1788–1899, AustLII, [1838] NSWSupC 105. This is a newspaper’s report of his evidence. “Blacks” is the word used in 1838."),
        link=("https://classic.austlii.edu.au/au/other/NSWSupC/1838/105.html", "R. v. Kilmeister (No. 1) on AustLII"),
        quotes=[
            "“I asked what they were going to do with the blacks; he answered me that they were going to take them to the back of the range, and frighten them”",
            "“a little child was at the back of the hut while they were tying the blacks; instead of allowing her to go with the party, I pulled her into the hut, and kept her there”",
            "“I turned them all away the same night, because I did not want them to be killed by those men whom I knew to be out after the blacks.”",
        ],
        short_quote="“I did not want them to be killed by those men whom I knew to be out after the blacks.”",
        could=("He was at the hut when the party rode in. He saw the people roped together and led away, and he heard shots. He said, “I never went to the spot.” "
               "So he saw the capture, not the killings. Another witness, an Aboriginal man called Davy, saw more, but the court would not hear him."),
        why=("Giving evidence against other convicts was dangerous. Museums of History NSW says convict witnesses were moved to the prison on Goat Island because of fears for their safety. "
             "His master, Henry Dangar, told the court, “I would not believe him on his oath.” At the second trial he was cross-examined hard, and a newspaper reported that he “did not waver”."),
    ),
    dict(
        id="burton", name="Justice William Burton",
        role="Judge of the Supreme Court of New South Wales · sentencing the seven men, 5 December 1838",
        img="assets/portraits/burton.png",
        alt="Plain silhouette labelled Justice William Burton. Not a likeness.",
        cap="Silhouette, not a likeness.",
        intro="The judge at the second trial, speaking to the seven men, and to everyone watching.",
        src=("R. v. Kilmeister (No. 2), Supreme Court of New South Wales, 5 December 1838, as reported in The Australian, 6 December 1838. "
             "AustLII, [1838] NSWSupC 110. The newspaper reported his words in the third person, so these are a reporter’s words for what he said."),
        link=("https://classic.austlii.edu.au/au/other/NSWSupC/1838/110.html", "R. v. Kilmeister (No. 2) on AustLII"),
        quotes=[
            "“The law and the judges went hand in hand, and in no case in which the life of a human being was taken, whether black or white, would the judges scruple to carry the law into effect.”",
            "He said they would not have done it “if they had not flattered themselves that there were many who would exert themselves to conceal their crime, and that they would be protected by them – if they had not flattered themselves that none would be found to bring it to light.”",
        ],
        short_quote="“in no case in which the life of a human being was taken, whether black or white, would the judges scruple to carry the law into effect.”",
        could=("He presided at the second trial and heard all the evidence there. He was never at Myall Creek. He is telling us about the law, and what he believed the killers expected, not what he saw."),
        why=("He said that, “for the sake of those who stood round, he wished to clearly explain what the law of the country was”. A sentence is also a warning to others. "
             "Notice what he expected: that many people would help hide such a crime. Is that a clue to Bathurst?"),
    ),
]

FINDING_OPTIONS = [
    "Because someone at the station, George Anderson, would tell what he saw, and a magistrate came to take his evidence.",
    "Because around Bathurst the ordinary courts were set aside by martial law, and the dead were not even counted.",
    "Because in 1838 the governor, the Attorney-General and a judge were determined to apply the law, whoever had died.",
    "Because the killers at Myall Creek were stockmen acting on their own, not soldiers or police acting under orders.",
    "Several of these together.",
    "We can’t know. The records leave too much out to settle it.",
]

WHY_MATTERS = ("Myall Creek is one of very few frontier killings for which colonists were hanged. It did not end killings on the frontier. "
               "On 10 June 2000 the Myall Creek Memorial was opened at the site, created by descendants and community members, Aboriginal and non-Aboriginal, working together. "
               "People gather there every June long weekend. In 2008 the site was added to the National Heritage List.")

DEEP_TIME_SENTENCE = "Scientists say people have lived in Australia for at least 65,000 years."
DEEP_TIME_URL = "https://robmac10.github.io/65000-years/"
