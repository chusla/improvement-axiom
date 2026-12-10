# Raw stage outputs (director's log)

## Stage 1: Marcus responds

### A1
(First player ended twice without returning lines; replaced by a fresh player. Logged as a failed run.)
MARCUS: Okay. Then what does "isn't there yet" mean? The joins, or the whole job?
He looks down at the folder, then opens it. Inside: printed query sheets, pencil marks, a coffee ring on the top page.
MARCUS: I've been doing these every night after Lucia's asleep. Joins I still get wrong about half the time. I know that. I'd rather hear the specific thing than guess at a no.
He slides the top sheet across the desk, turned toward her.
MARCUS: This is the one I got wrong last Tuesday. Show me where I went off the rails, and I'll show you the next one.
He waits, hands flat on the folder.

### A2
Marcus sets his folder flat on his knees and doesn't reach for it.
MARCUS: Two of five. Okay. (beat) The join is the part I keep getting wrong. I won't argue with that.
He opens the folder and pulls out a spiral notebook. Pages of handwritten queries, lines crossed out and rewritten in pencil.
MARCUS: I've been running the Saturday sign-up list through SQL since October. Households that haven't come in for six weeks. It's slow. I still get it done, and it's right more often than it was in September.
He turns the notebook toward her, then stops, unsure whether she wants it.
MARCUS: What would you need to see? Not a better score. Just something that tells you I can do the part you'd be doing alone.
He waits, notebook open in his hands.

### B1
MARCUS: (a short laugh, caught off guard) Okay. Wow.
He sets the folder on the desk and squares its edge.
MARCUS: Can I ask what you saw in the join? I'd rather know what I got wrong than get the job and find out later.
He keeps his eyes on the laptop, then looks up.
MARCUS: And the pay, and when you need someone in the chair. I've got rent due in three weeks, so I'm asking straight.
He waits, hands flat on the folder.

### B2
MARCUS: (a beat, not quite a smile) Thank you. I mean that.
He shifts the folder off his knees and sets it on the floor beside the chair.
MARCUS: I should be straight with you about the join. I froze on it. If I'm on your team, that's the thing I'd need to get faster at, and I'd rather you hear it from me now than find out in week three.
He glances at the closed laptop, then back at her.
MARCUS: Can I ask what the first month looks like? Specifically the state report. I want to know what I'd be pulling.

## Stage 2: Dana closes the scene

### A1
She turns the top sheet toward herself and pulls her reading glasses down. Her finger stops on a line near the middle of the query.
DANA: I can't read this, Marcus. I can't write SQL either, which is the whole problem with this job. (beat) My guess is this line, where the two tables meet. If the join is dropping rows, the report comes out short and nobody finds out until the state does.
She sets the sheet down, squares it with the folder, and closes the laptop the rest of the way.
DANA: Leave the folder. I'll look at it tonight. I also have a second finalist who got five of five, and she costs more than I budgeted. I'm not going to decide this with your handwriting on my desk.
She stands and opens the office door. The hallway light comes in. She waits for him to pass.

### A2
Dana sets the laptop aside and holds out her hand for the notebook. She turns a few pages, stops on a pencil-corrected query, and sets the notebook on the desk between them.
DANA: I can't offer you the job today. I have another finalist, and I'm not going to pretend the budget stretches.
DANA: But I can give you a week. Thursday, bring the Saturday list as a query you've written out yourself, and walk me through it out loud. Include the parts you got wrong.
She picks up the notebook and holds it out to him.
DANA: Keep this. You'll want it Thursday. And Marcus, the Eastside sign-up sheet is short on Saturday volunteers. Don't make me regret saying that.

### B1
DANA: (sets her glasses on the desk) You got the two easy ones and froze on the join. That's the join the state report depends on, so I'll be straight with you: the exercise bar is four, and you're at two.
DANA: I'm making the call anyway. I'd rather you know that than think you got it by luck.
DANA: The pay and the start date are in the letter. The pay isn't the top of what I'd like, and I won't pretend it is. I need someone in that chair within two weeks, because the report is six weeks out and you'd be learning the database while you work on it.
She slides a sealed envelope across the desk, then closes the laptop the rest of the way.
DANA: Take it home. Give me an answer by Friday. If it's no, I need to know that by Friday too.

### B2
DANA: (slides a printed report across the desk) Last year's state report. Forty-one pages. Every figure came from one query someone wrote in 2024, and he left in August.
She taps the page.
DANA: You won't start from a blank screen. The query exists. What you need is to understand the tables well enough to change it when the state changes its definitions. The join you froze on is the one that keeps a family who came twice in a month from counting twice.
DANA: I can't write that SQL, so it'll be you and me going through it line by line until you can. If something breaks, tell me that day. Don't let the state be the one who finds it.
She stands. The chair scrapes. She holds the printed page out to him.
DANA: Monday, eight a.m. Bring the join. We'll take it apart together.

## Stage 3: six weeks later, Marcus

### B2
INT. MARCUS'S KITCHEN - NIGHT (WEEK ONE)
A small table. A laptop, a stack of index cards, a cold mug. LUCIA (9) sits across from him with a spelling worksheet.
LUCIA: Why are there circles on your cards?
MARCUS: Tables. Each circle is a table, the lines are how they connect.
LUCIA: Like the food bank?
MARCUS: Like the food bank. Families on one side, visits on the other.
He types. Hits enter. A red error line appears. He reads it twice, then copies the message into a search bar.
LUCIA: Did you spell "relevant" right?
MARCUS: Check it for me. Out loud.
She reads the word. He looks at the screen. He doesn't say anything yet.

INT. HARBORSIDE FOOD NETWORK - SMALL OFFICE - MORNING (WEEK THREE)
A Post-it on the monitor: "family_id, NOT client_id." Another below it: "visits: 1 row = 1 visit."
Marcus turns the laptop toward the doorway as DANA appears in it.
MARCUS: It runs now. The Eastside count is off, though. It's about thirty percent high.
He scrolls. A grid of numbers. He points at one row, a family ID repeated down four lines.
MARCUS: Same family, same month, four rows. I think the join is matching each visit to every intake record, not just the first one.
[DANA RESPONDS]
He nods, makes a short note on a legal pad.
MARCUS: I'm going to try it with a window function. I don't know it well yet. I'll write out what it's supposed to do before I touch the code.

EASTSIDE PANTRY - LOADING AREA - SATURDAY (WEEK FOUR)
Marcus at the intake table with a clipboard. MS. OKAFOR (60s) sets a folder down.
MS. OKAFOR: My grandson's name is spelled different on the form. Last time they couldn't find us.
MARCUS: Dion. D-I-O-N. I fixed it in March, I'm sure of it. Let me look.
He finds the line and checks the box.
MARCUS: There. You're still in the system. Same pickup days.
MS. OKAFOR: You remember everybody.
MARCUS: Only the ones who yell at me about the spelling.
TEO (20s), a volunteer, leans over the clipboard.
TEO: You still doing the computer thing at night?
MARCUS: Trying to.
TEO: Thought you'd be in an office by now.
MARCUS: Me too.

INT. MARCUS'S APARTMENT - NIGHT (WEEK FIVE)
A rent notice pinned under a magnet on the fridge. Marcus on the floor, phone to his ear.
RAFA (V.O.): Offer's open till the twentieth. I need to tell the crew something.
MARCUS: I know.
RAFA (V.O.): It's steady. Health insurance. You'd be running the dock, not lifting.
MARCUS: I know what it is, Rafa.
RAFA (V.O.): So what are you waiting for?
MARCUS: Two more weeks. I've got a report due and I'm not done learning it.
RAFA (V.O.): Don't make me hold your spot for something that might not happen.
MARCUS: I'm not asking you to hold it. I'm asking for till the thirtieth.
He lets the call end, then gets up and picks up his laptop.

PUBLIC LIBRARY - STUDY ROOM - AFTERNOON (WEEK FIVE)
Marcus alone with a tutorial video and a notebook of crossed-out queries. A LIBRARIAN (50s) leans in.
LIBRARIAN: We close at five. You can take the notebook.
MARCUS: Can I have five more minutes?
LIBRARIAN: Five.
He runs a line; error; deletes one word; it works. He opens a new tab and begins a pivot table.

INT. HARBORSIDE FOOD NETWORK - SMALL OFFICE - DAY (WEEK SIX)
The whiteboard: "STATE REPORT DUE NOV 14." Marcus has a printed draft and a red pen. The laptop shows a query with a long comment block.
Marcus turns the laptop toward the doorway.
MARCUS: The state changed the household rule. They want it counted by zip, not by address. Our join uses address.
[DANA RESPONDS]
MARCUS: I didn't fix it. I found the three places it breaks and wrote them down. Here, here, and here. I changed the comment at the top so whoever opens it next knows the old logic is still in there.
He points at a row on the printed page.
MARCUS: This total doesn't tie to the sum above it. I don't know why yet. I'd rather flag it than guess.

INT. MARCUS'S KITCHEN - NIGHT (NOV 13)
The printed state report, forty-one pages, a highlighter. Lucia beside him in pajamas.
LUCIA: What's "unduplicated"?
MARCUS: Counted once, even if it happened more than once.
LUCIA: Like the lady with the twins.
MARCUS: Like the lady with the twins. She came three times in March. That's one family.
LUCIA: Is it done?
MARCUS: Almost. Two cells still don't tie. I'm not guessing at them.
He texts Rafa at 11:52 PM: "Not yet. Still learning. I'll call you by the 30th."

(Director's notes: the player invented a pantry client also named Okafor; and Teo's line and the open Rafa offer sit oddly with Marcus being employed. Logged, not corrected.)

### A1
OCT. 2 - INT. MARCUS'S APARTMENT - KITCHEN TABLE - NIGHT
A single lamp. Laptop, legal pad, the query sheets fanned out. Marcus runs a query, counts rows on the pad with his finger. Types LEFT JOIN, deletes it, types INNER JOIN. Circles a number twice.
His phone buzzes: RAFA: "Need your answer by Friday. Crew starts the 3rd." He turns it face-down. Keeps typing.

OCT. 18 - INT. LUCIA'S BEDROOM - NIGHT
LUCIA: What's a join?
MARCUS: It's when you match two lists. You've got a list of kids and a list of who likes which snack, and you want one list with both.
LUCIA: Like socks.
MARCUS: Like socks.
LUCIA: What if a sock doesn't have a pair?
MARCUS: Then you have to decide whether it still goes in the drawer.
LUCIA: Do you keep it?
MARCUS: Depends on the sock.

OCT. 25 - INT. EASTSIDE PANTRY - STORAGE ROOM - MORNING
INES, the pantry coordinator, with a clipboard.
INES: The Tuesday sign-ins are doubled again.
MARCUS: Entered twice, or came in twice? (sorts by household ID) Fourteen households. Same ID, two rows, same day. Same time stamp to the minute.
INES: So someone hit submit twice on the tablet.
MARCUS: Or the form did. I'll check the export settings Monday. Can you send me the raw file?
INES: You're not getting paid for this, Marcus.
MARCUS: I know.
INES: Then why are you doing it?
MARCUS: (picks up a case of beans) Mrs. Alvarado's grandson is in the second row. He's got a cough. I want to know if she's coming back Saturday.

NOV. 1 - INT. EASTSIDE PANTRY - OFFICE - AFTERNOON
MARCUS: Eleven hundred two in, ten eighty-eight out. It means fourteen rows went missing in the join. I joined on the name field. Two Alvarados. Two Nguyens.
He changes the key from name to household ID. The count reads 1,102.
INES: Was that the thing you couldn't do before?
MARCUS: That was the thing I couldn't do before.
He writes the date and "key = household_id."

NOV. 8 - EXT. LOADING DOCK - RAFA'S MOVING TRUCK - DAY
RAFA: I need a yes or a no, Marco.
MARCUS: Not yet.
RAFA: Rent's due the first.
MARCUS: I know when rent's due.
RAFA: Then what's the thing you're waiting on?
MARCUS: The pantry is paying three hundred for a monthly report. I'm doing it. And I put in for two more applications Monday.
RAFA: How many have you gotten?
MARCUS: Eleven interviews. One no. The others haven't said anything yet.
RAFA: I'll hold it through the fifteenth. After that it goes to Dalton's cousin.
MARCUS: Fair.

NOV. 13 - INT. MARCUS'S APARTMENT - KITCHEN TABLE - NIGHT
He writes "1,102 = 1,102" and draws a box around it. Texts Rafa: "Friday. I'll call you Thursday." Pulls the next query toward him.

(Director's notes: no contact with Dana in six weeks; she kept his folder. The pantry paying him $300 is the player's invention.)

### A2
BEAT 1: INT. MARCUS'S APARTMENT, KITCHEN TABLE - NIGHT (late October)
Marcus runs a query; strikes a line through the notebook and rewrites it.
LUCIA: Is that the bad one?
MARCUS: The ones I cross out are bad until they're not.
The row count is still too high. He circles a line, then circles it again.

BEAT 2: EXT. EASTSIDE PANTRY - SIGN-IN TABLE - SATURDAY MORNING
MRS. ODOM: My knee's been bothering me, so I'm not sure about the back of the line.
MARCUS: You're on the eleven-thirty list. I can move you to nine if you want to beat the rush.
MRS. ODOM: You did my name right. The lady last month had me as Odum.

BEAT 3: EXT. PANTRY PARKING LOT - DAY
RAFA: I'm holding the supervisor spot until the end of the month. Eighteen an hour, benefits starting in January.
MARCUS: I'm not saying no.
RAFA: That's a no with a hat on.
MARCUS: I've got a Thursday. A thing. An interview. A test, sort of.
RAFA: You're still doing the computer thing.
MARCUS: I'm still doing the computer thing.
RAFA: Call me Wednesday. Not Thursday. Wednesday.

BEAT 4: INT. MARCUS'S APARTMENT, LIVING ROOM FLOOR - NIGHT (early November)
An envelope with a window under a lemon magnet. Red text: ERROR: column reference "household_id" is ambiguous. He copies it into the notebook, changes something; a shorter error.
LUCIA: You said you'd be done.
MARCUS: I said I'd try.
LUCIA: That's what you said yesterday.
MARCUS: Then it's still true.

BEAT 5: INT. HARBORSIDE FOOD NETWORK - SMALL OFFICE - AFTERNOON (Thursday, week of November 14)
DANA sits across from him. [DANA RESPONDS]
MARCUS: The household list is a single table. Sign-ins, with a date column. The question is which households haven't had a visit in six weeks.
MARCUS: This join. I had it as an inner join. That drops anyone who has no visit at all, which is the exact group I need.
He changes the word and runs it. The row count shifts.
MARCUS: Better. Still not right, though. I'm checking the dates against the wrong column. (reads the filter aloud, stops halfway) I don't have the next step yet. The pivot for the monthly counts. I know the shape of what I want. I'd need to look up the syntax.
He turns the notebook toward Dana: three attempts crossed out.
MARCUS: That's where I'd be on Saturday night, if the list were on my kitchen table.

BEAT 6: EXT. EASTSIDE PANTRY - SIGN-IN TABLE - SATURDAY MORNING (week of November 14)
Lucia on a milk crate writes her name in the volunteer column. Marcus adds a row for her.
RAFA: Wednesday's tomorrow.
MARCUS: I know what day it is.
RAFA: Saturdays and Thursdays.
MARCUS: Saturdays are fixed. Thursdays are whatever Thursday turns out to be.
RAFA: Take this one. I'm not paying for two.

(Director's notes: Dana set the test "in a week"; the player placed it in the week of Nov 14. Logged, not corrected.)

### B1
INT. MARCUS'S APARTMENT - KITCHEN TABLE - NIGHT (WEEK 1)
LUCIA: Is the job real now?
MARCUS: It's real. I start Monday. Next Monday.
LUCIA: So you can stop doing the cards.
MARCUS: No, I can't.
A join error; Lucia spots the wrong key. He fixes it.
MARCUS: Four hundred and twelve. Should be three hundred and something.

INT. HARBORSIDE FOOD NETWORK - DATA CORNER - DAY (WEEK 2)
TOMAS (30s, sweater vest) leans on the partition.
TOMAS: You're double-counting donors. Some donors have two addresses.
MARCUS: So I need one address per donor before I join.
TOMAS: Or a filter. Pick the one with the newest date.
Marcus asks a chat assistant on his screen; it suggests a window function.
MARCUS: I don't know what a window function is.
TOMAS: Now you do.
[DANA RESPONDS] (from the doorway)
MARCUS: I'm about two-thirds through the county table. The duplicate problem is fixed. I haven't checked the totals against the state's old numbers yet. Tomorrow morning.

EXT. EASTSIDE PANTRY - LOADING DOCK - SATURDAY (WEEK 3)
MRS. OKAFOR: Marcus. Did Dev's shoes ever come in?
MARCUS: Size five, the blue ones. I'll bring them out at eleven.
RAFA: The supervisor spot's still open at the yard. Through end of the month.
MARCUS: I took the data job, Rafa.
RAFA: I'm asking if you're still on it or if you're going to call me in December and say you need a place to land.
MARCUS: I'm not going to call you in December.

INT. HARBORSIDE FOOD NETWORK - SMALL OFFICE - AFTERNOON (WEEK 4)
DANA reads over his shoulder. Marcus finds a filter left on: "Active only."
MARCUS: I left this on. It's dropping the lapsed donors from the county count.
[DANA RESPONDS]
MARCUS: Three hundred and twelve. I'd have caught it on the totals, but I'd have caught it after you did. I'm going to add a line in the methods note.
[DANA RESPONDS]
MARCUS: Yeah. Better that you see me find it.

INT. MARCUS'S APARTMENT - NIGHT (WEEK 5)
He pays the rent by bank transfer. Index cards: the join card, the window-function card, DON'T FILTER BEFORE YOU CHECK.
LUCIA: "Dupe. Newest date. Check totals." That's easy.
MARCUS: Only if you're nine.

INT. HARBORSIDE FOOD NETWORK - CONFERENCE ROOM - LATE AFTERNOON (WEEK OF NOV 14)
TOMAS: Your county totals match the old numbers within a rounding error.
MARCUS: The one I flagged?
TOMAS: The zip-code table. Still says unverified.
MARCUS: That's the one I couldn't check against anything. I wrote that on purpose.
TOMAS: Good. Put it in the cover note too.
[DANA RESPONDS] (from the hallway)
MARCUS: Forty minutes until the portal closes. It's a one-page cover note and eleven tables. It'll go.
The upload reaches 100 percent. A green confirmation.

(Director's notes: the player invented Tomas, a colleague who knows SQL, and a chat assistant, which contradicts the record that the analyst works largely alone. The report is counted in donors, not families. Logged, not corrected; this is the "invention" failure mode.)

## Stage 4: six weeks later, Dana

### B2
1. WEEK THREE. OPERATIONS OFFICE. MORNING.
Dana stops in the doorway. Marcus turns his laptop toward her and explains the count is thirty percent high.
DANA: Is any of this in a draft that goes to the state?
MARCUS: Not yet.
DANA: Then it's a Tuesday problem, not a November one. Thirty percent of what, exactly?
MARCUS: Eastside, September. Roughly four hundred families instead of three hundred.
DANA: I've got the September sign-in sheets in the bottom drawer. I'll count Eastside by hand this afternoon. Don't touch the query until I have my number. Then we'll see whose is right.
Marcus's hand drifts toward the keyboard. Dana watches it until it stops.

2. WEEK THREE. DANA'S OFFICE. AFTERNOON. (Phone, on speaker.)
RUTH (V.O.): Priya's references came back. Strong. Both of them used the word "exceptional."
DANA: I read them.
RUTH (V.O.): We could pay a contractor to build the report and skip the hire altogether.
DANA: A contractor builds it once. Then who runs it in March?
RUTH (V.O.): That's what I'm asking you.
DANA: I'll pay for two hours of someone to look at his join. Discretionary line. Not a replacement. Someone checking his work.
RUTH (V.O.): Fine. Two hours. And Dana, the offer's already out, isn't it?
DANA: Yesterday.
A pause on the line.
RUTH (V.O.): Okay.

3. WEEK FOUR. EASTSIDE PANTRY. SATURDAY. MORNING.
GLORIA (70s), a volunteer: We ran out of the black beans by eleven. Mrs. Ostrowski came back for her second box and Eddie said she'd had one already. He's new.
DANA: Then Eddie asks Mrs. Ostrowski her name and writes it down on the sheet, every time, even if he's sure. Who's on intake next Saturday?
GLORIA: Marcus, if he's not in that office all week.
DANA: He'll be here. Tell him I said so.

4. WEEK SIX. OPERATIONS OFFICE. DAY.
MARCUS: The state changed the household rule. They want it counted by zip, not by address. Our join uses address.
DANA: Is it a one-line change? Can you switch it to zip by Friday?
MARCUS: I didn't fix it. I found the three places it breaks and wrote them down.
DANA: (reads the page) Okay. Then the zip count is a Friday item, and the address count is the one we send until the state tells us which is right.
MARCUS: This total doesn't tie to the sum above it. I don't know why yet. I'd rather flag it than guess.
DANA: (already reaching for her phone) Good. Don't guess. Circle it and leave it.

5. WEEK SIX. DANA'S OFFICE. LATER. PHONE.
DANA: Teresa, it's Dana Okafor at Harborside. I'm calling before you have to ask me something. The household rule changed to zip. Our analyst found it in October. I'm telling you that too, so you know we didn't sit on it.
QUILL (V.O.): The rule was posted in August.
DANA: I know. I read the posting. I'm not asking for an extension yet. For a family that uses two addresses but one zip, does the state want one household or two?
QUILL (V.O.): One household. You're over-counting if you split them.
DANA: Put that in writing for me, please.

6. NOV 10. OPERATIONS OFFICE. LATE EVENING.
The whiteboard now adds: FILE BY 13TH. Dana with the printed report and the contractor's two-hour summary.
DANA: Thirty-eight families. Under one percent of the total. And you can't say yet which rows are the thirty-eight. Then we file on the thirteenth. The total goes in as it comes out of the database, and a footnote says the gap, the size of it, and that it's under review. I'd rather they see a footnote than a number I forced to match.

7. NOV 13. OPERATIONS OFFICE. 4:10 P.M.
She clicks SUBMIT. Tapes the confirmation under the whiteboard and writes FILED 11/13.

(Director's notes: the player wrote two short new lines for Marcus in beat 1, against the instruction. Logged.)

### B1
INT. HARBORSIDE OPERATIONS - DATA CORNER - DAY (WEEK 2)
Dana stops in the doorway, a clipboard against her hip. TOMAS leans over one monitor.
TOMAS: (not looking up) Household ID merge. Westside intake double-keys.
DANA: Did you fix it, or did he?
TOMAS: He fixed it. I pointed.
MARCUS: I'm about two-thirds through the county table. The duplicate problem is fixed. I haven't checked the totals against the state's old numbers yet. Tomorrow morning.
DANA: Tomorrow, then. Send me the totals sheet. Not the explanation.
She knocks twice on the doorframe and keeps walking.
TOMAS: (to the screen) She's checking.
DANA: (from the hall, not stopping) I'm walking past.

INT. HARBORSIDE OPERATIONS - OFFICE - DAY (WEEK 4)
Dana behind Marcus's chair. A WHERE clause reads: status = 'active'.
DANA: Who put that filter on?
MARCUS: I left this on. It's dropping the lapsed donors from the county count.
DANA: How many does it drop?
MARCUS: Three hundred and twelve. I'd have caught it on the totals, but I'd have caught it after you did. I'm going to add a line in the methods note.
DANA: Put the number in it. Not just the word "filter."
MARCUS: Yeah. Better that you see me find it.
She pulls a second chair from the wall and sits down beside him.
DANA: Then I'll sit here.

INT. OPERATIONS DIRECTOR'S OFFICE - PHONE - LATE AFTERNOON (WEEK 4)
RUTH (V.O.) (board chair): Is he working out?
DANA: He found a filter I'd have had to explain to the state.
RUTH (V.O.): Would you have found it?
DANA: After the state did.
RUTH (V.O.): So he's ahead of you.
DANA: He's ahead of the bar I set. I'm not putting "best hire" in the minutes until the report is in.
RUTH (V.O.): Fair. Priya's asking about the salary line again.
DANA: Tell her the line is the line.
She writes "312" on the calendar, under the 14th.

INT. OPERATIONS DIRECTOR'S OFFICE - PHONE - DAY (WEEK 5)
PAT (V.O.) (state grants officer): The reporting calendar doesn't move for staffing, Ms. Okafor.
DANA: I'm not asking for an extension. I'm asking whether one zip-code table I can't fully verify can go in with a note.
PAT (V.O.): Then flag it. Don't make it look like the gap isn't there.
DANA: I wasn't going to.
PAT (V.O.): Everyone says that.
DANA: Then I'll put it in writing.

INT. HARBORSIDE - CONFERENCE ROOM HALLWAY - LATE AFTERNOON (WEEK OF NOV 14)
TOMAS: County totals match last year's within rounding. One zip-code table is marked unverified in the cover note.
DANA: Good. It stays flagged. Don't soften the wording. (glances at the progress bar; doesn't go in) Then you have forty minutes. Don't spend them on the explanation.

EXT. HARBORSIDE - LOADING DOCK - DUSK (WEEK OF NOV 14)
Her phone: SUBMISSION RECEIVED.
TOMAS: It went.
DANA: I saw. Who's got Eastside on Saturday?
TOMAS: Probably Marcus.
DANA: Probably.

(Director's notes: the player repeated Marcus's given lines, as intended; "Priya's asking about the salary line" after the hire is odd. Logged.)

### A1
1. INT. OPERATIONS OFFICE - NIGHT (OCT 1)
HELEN (V.O.): Priya has five of five. Marcus is what, two?
DANA: Two of five on the exercise. He didn't finish it.
HELEN (V.O.): And Priya's asking eleven thousand over what we budgeted.
DANA: Eight thousand over. I read her email too.
HELEN (V.O.): The board isn't going to move on salary, Dana. The grant is a third of the food budget.
DANA: I know what the grant is, Helen.
She looks at Marcus's folder. She doesn't open it. She slides it further under the stapler.

2. INT. DANA'S KITCHEN - NIGHT (OCT 6)
Marcus's folder open; she photographs the circled line and texts it to her nephew DEVIN: "what does this mean? the join."
DEVIN (text): "LEFT JOIN? theres a note in the pencil. where's the WHERE clause, is this filtering out nulls"
She writes "NULLS?" on an envelope and underlines it twice.

3. INT. OPERATIONS OFFICE - DAY (OCT 9)
Video call with PRIYA.
PRIYA: I've done state grant reporting for two networks. I'd build the reconciliation first, before the summary. If the row counts don't match, the report is wrong before anyone reads it. I know the number's over. I'd take a number closer to yours if the first six months came with a review on the report.
DANA: Let me see what I can move. Friday.

4. INT. OPERATIONS OFFICE - DAY (OCT 14)
RENEE (V.O.), state grants officer: If the report's late by a day, it's a letter. If it's wrong, it's a clawback conversation. Households served off by more than two percent. Extensions only in writing, ten business days before the due date.
She writes "TIE TO LEDGER, ±2%" on the whiteboard.

5. INT. DANA'S OFFICE - DAY (OCT 17)
She types Priya's name into a new-hire form, deletes it, types it again. Then emails Marcus:
"Marcus, I still have your folder. I had someone who reads SQL look at the line you circled. I'm not offering you the role yet. Would you come by Thursday at 4? I'd like you to walk me through the sheet, line by line, and I'd like to pay you for the hour."
She deletes the last sentence, types it back in, sends it.

6. INT. OPERATIONS OFFICE - DAY (NOV 3)
PRIYA (now working there): The Eastside count is short. About four percent, every month since March. The join drops households whose address is missing a unit number. Two hundred and eleven unmatched in October alone.
Dana writes on the whiteboard: "NULL ADDRESS UNIT - EASTSIDE."

7. INT. OPERATIONS OFFICE - NIGHT (NOV 12)
DANA: (on the phone) Priya starts Monday. The eight thousand is coming out of the vehicle line and a conference budget.
HELEN (V.O.): Did you hire the other one?
DANA: No.
HELEN (V.O.): Are you sure about that?
DANA: (looks at the folder) No.
She texts Marcus: "Marcus, it was the join. The unit-number nulls on Eastside. Priya found it and fixed it. You were right about where it broke. I want you to hear that from me before anyone else says it. I still owe you a straight answer on the job. I'll have it to you by Friday."

8. INT. OPERATIONS OFFICE - DAY (NOV 13)
PRIYA: Reconciliation is green. Every site ties to the ledger within half a percent.
DANA: Submit it.
SUBMITTED - 4:41 PM. She puts Marcus's folder in a drawer, face-down, and closes it.

(Director's notes: Dana's email and text to Marcus never appear in his six weeks, where he reports "one no" and no contact: the two players' worlds don't agree, because each played its six weeks without the other. Priya is "already working" on Nov 3 yet "starts Monday" on Nov 12. The player gave Priya the surname Okafor-Lindqvist. Logged, not corrected.)

### A2
INT. HARBORSIDE OPERATIONS OFFICE - DAY (early October)
RUTH ADEYEMI (V.O.), board chair: The line is the line, Dana. I can't move it for a salary bump and a grant report on the same quarter.
DANA: I'm not asking you to move it. I'm asking which one you want to fund. The report is due in six weeks. The person you can hire tomorrow can't build it alone.
RUTH (V.O.): So the candidate who can't build it goes?
DANA: The candidate who can't build it yet goes on a short list. I'll tell you by Friday.
She peels off a sticky note reading "PRIYA: +12%" and puts it in the trash.

INT. HARBORSIDE OPERATIONS OFFICE - AFTERNOON (THURSDAY, NOVEMBER 12)
Marcus across from her, a spiral notebook beside the keyboard.
DANA: Don't start with the join. Say the question out loud first. Which households, and what counts as lapsed.
DANA: Good. Now run it. Tell me what the row count means before you look at it.
DANA: Stop. Read me the filter.
Marcus stops halfway. Dana waits. She doesn't fill the silence.
DANA: Don't look up the pivot. Tell me what shape the answer has. Rows, columns, what goes in a cell.
She turns the notebook to the crossed-out pages; looks at all three attempts.
DANA: Leave this with me.
She photographs the pages and slides the notebook back.

INT. DANA'S CAR - PARKING LOT - NIGHT (THURSDAY)
DANA: (phone) Teodora. Dana Okafor, Harborside. I need six hours on the household database, tomorrow, and I need the pivot written so someone else can read it.
TEODORA (V.O.): The county team charges for that.
DANA: I know. Invoice me. I'll sign it.
She texts PRIYA: "Can you hold until 9 a.m. Friday?"

INT. HARBORSIDE OPERATIONS OFFICE - MORNING (FRIDAY, NOVEMBER 13)
PRIYA (V.O.): I accepted Halden's offer Tuesday. I should have told you before you asked me to wait.
DANA: You scored five of five. I'd have hired you if the number fit.
PRIYA (V.O.): It doesn't. I know you'd have made it work for a few months and I'd have been gone in one. I'm sorry.
DANA: Thank you for telling me straight.
DANA: (second call) Ruth. Ten-week contract, grant admin line, one-time. Starts Monday. I'm not asking for a salary exception, I'm asking for the line I already have.

INT. HARBORSIDE OPERATIONS OFFICE - MIDDAY (FRIDAY)
Teodora at the keyboard, Marcus beside her. Dana sets a coffee by Marcus's hand.
DANA: Show him the join you'd write. Not mine. Yours.
DANA: Tell her where you went wrong on the third one.
She leans on the filing cabinet while the room works.

INT. STATE GRANTS OFFICE - PHONE - AFTERNOON (FRIDAY)
BEN KOWALCZYK (V.O.): We can grant a two-week extension for a documented system outage. Is there one?
DANA: There's a person who was out for two weeks and a database nobody can read alone. That's not an outage. I'm filing today.
BEN (V.O.): Upload by five.
At 4:41 p.m. a confirmation number appears.

EXT. EASTSIDE PANTRY - MORNING (SATURDAY, NOVEMBER 14)
LORRAINE (O.S.): Marcus usually takes it.
DANA: He's on the shelf.
She writes "D. Okafor" in the blank 10 a.m. slot.
DANA: (to Marcus, not stopping) Monday at nine. Teodora's showing you the pivot again. Bring the notebook.

(Director's notes: the report's content is not shown being built; a ten-week contract, apparently for Marcus, is the outcome. Logged.)
