# The Source Code Is Available. That Doesn’t Mean You Understand It.

There’s a degree of irony in building a framework to help people review other people’s software and then having to spend time working out why your own software can’t give you a straight answer.

I’d included a fictional subscription agreement in which an investor had committed £125,000. To see whether the framework would pick up an incorrect answer, we deliberately had a little test application return £125. It even referenced the right document.

The result was inconclusive.

There was actually a perfectly sensible bit of thinking behind how I’d managed to get this wrong. If I’m testing whether somebody can see a document they shouldn’t have access to, I’d quite like to establish that somebody who *should* have access can see it first. Otherwise, I could switch the application off and take a great deal of comfort from how well my information barriers were working. I’d carried that thinking across to the extraction of information from a document and, in doing so, made the ability to extract the correct amount a prerequisite for testing whether the application could extract the correct amount.

All 21 of the framework’s own tests passed. I suspect I’d have found this considerably funnier had somebody else done it.

## What would you like me to have a look at?

If you sent me a link to a GitHub repository and asked me to have a look at it, I could quite happily lose an afternoon looking at how somebody had chosen to build something. I’d have a view on some of the decisions they’d made, find a few things I’d have done differently and, more than likely, come across something I wish I’d thought of myself. Whether any of that would be particularly useful to you is another matter.

Let’s say you’re a lawyer and you’ve found a tool that’ll summarise a bundle of documents locally. You’ve got a client who’s quite happy for you to use AI but has stipulated that their documents can’t be sent to an external model provider. You’d like to know whether you can use it.

The README tells me how to build a Docker container, which I’m quite happy to do. I’m slightly less clear on why either of us should need to build one to find out what the author means by ‘locally’. I can run an application on my laptop which sends the entire contents of a document to somebody else to process. Equally, I might have something which does all of that processing on my laptop, right up until the point at which the local model becomes unavailable and the application helpfully tries an alternative.

I’ve got access to the source code, so I can go and have a look. That’s a significant advantage and one of the reasons I’m so interested in open source. I’m also interested in how much work I have to do to give you an answer, and how much of that work the next person who comes along is going to have to repeat.

## Somewhere in the 800 decision records

I like people documenting why they’ve made a particular decision. Having spent a reasonable proportion of my career working on software that other people have written, I’d quite often have settled for knowing what on earth they were trying to do. I’ve had much the same experience revisiting my own code.

Give me 800 architectural decision records, however, and I’ve potentially got another job.

Somewhere in amongst them there’s a decision to allow the application to use an external provider if the local model fails. There’s a subsequent proposal to remove that functionality and an example configuration which still appears to enable it. I can ask an AI coding agent to read the lot and give me a fairly convincing account of how the thinking evolved. What I need to know for the purposes of our conversation is which of those decisions made it into the version you downloaded on Tuesday.

Suppose it turns out that the functionality was removed three releases ago. The example configuration relates to an older version and, as part of the change, somebody introduced a test which deliberately makes the local model unavailable and checks whether anything gets sent elsewhere. I’m going to come away from that exercise with a fairly favourable view of the person who made the change and a suggested amendment to the README.

What I’m finding increasingly difficult to judge is how much additional confidence I should take from finding the same answer in the code, the documentation and the tests. If I give a coding agent my slightly flawed understanding of a problem and ask it to build the functionality, document the decision and write the tests, there’s a reasonable chance I’ll end up with three very well-produced, mutually supportive accounts of the same misunderstanding. By the time you come to review it, you’ve got considerably more material to get through and very little by way of an independent challenge to my original thinking.

One of the things I really like about AI-assisted development is that somebody who understands a particular problem in legal practice can have a go at solving it over a weekend. Come Monday morning, though, I’d love to be a fly on the wall when they show it to the person who sits next to them.

## Who was a director on 31 March?

Imagine I’ve built a little application to help somebody in our corporate administration team prepare a set of board minutes. One of the things I’ve decided I can save them doing is typing out the names of the directors present at the meeting.

The meeting was held on 31 March. There was a change of director on 1 April and you’re writing up the minutes a few days later. The application has gone off to the register, retrieved the current directors and populated your document for you. You can follow the link back to the register and verify every single name.

I can well imagine writing a test which compared the names in the document with the names in the register and being quite pleased with myself when they matched. It would take somebody who regularly prepares board minutes very little time to point out that I’d looked at the wrong date.

I could fix that, of course, and still have absolutely no idea who turned up.

I think we underestimate the contribution somebody working in corporate administration could make to a software project simply by supplying a decent example. They’d know to put the meeting and the preparation of the minutes either side of a change of director. They might also suggest that, whilst we’re at it, we make sure one of the directors sent their apologies. I could have written every line of that application and still have needed somebody to give me those two examples.

There’s a slightly different example I’ve been playing around with which comes from thinking about firms that provide both legal and governance services. Suppose the firm administering the company also advises the client on a dispute. A lawyer makes a piece of advice available to the administrator for the limited purpose of preparing a board resolution. Whilst they have access, the administrator uses the application to produce a summary. A week later, their access to the advice is withdrawn.

Let’s assume the client expects the administrator to lose access to the summary as well. I want to know whether they can still find it. I also want to know whether they can get on with administering the company, which takes me back to my £125,000 problem and the merits of establishing that something still works.

## The bit we end up owning

I’m conscious that it’s very easy to sit on the receiving end of somebody else’s freely available work and come up with a long list of things you’d like them to do differently. I’d imagine I could produce a fairly substantial one myself, particularly if I wanted to connect their application to our own AI infrastructure, change where it stores documents and integrate it with our identity provider.

We could, of course, make those changes ourselves. I’d be interested in revisiting the original comparison of licence fees six months later when the maintainer has rewritten the bit we’ve spent six months customising and the latest release contains a security fix we need. Being able to see the change, the discussion around it and the test the maintainer has added gives us a considerable head start. We still need somebody who understands whether the problem exists in our version, whether the fix works with the changes we’ve made and how we’re going to get it out to the people using it.

We may well have decided that’s a perfectly sensible way to spend our engineering budget. I’d just like to have included it in the budget.

It’s also why I’d be wary of drawing too many conclusions from the number of people contributing to a project, or the number of issues they’ve publicly acknowledged. I can learn a fair amount from following one awkward problem through the discussion, the fix and the release, particularly if I can work out what I’d need to do about it in our own installation. At some point I think it’s reasonable for the person maintaining the project to wonder why, if we’ve got the time and expertise to do all of that, we haven’t offered to help.

## Trying it on my own software

I’ve pulled these ideas together into a practical review guide and a set of tests under the fairly lengthy title of **Open Technology Assurance for Professional Services**, or **OTAPS**. Having spent quite a bit of time thinking about how difficult some projects make it for a non-technical person to get started, I thought I’d better have a look at my own quick start instructions.

The first thing I’d asked people to do was set up a Python environment.

You can now start with a browser, a blank page and something you’d like to use the software for. There’s a collection of fictional legal and governance scenarios for anyone who wants to go further. My hope is that, having done a review, we’ll have something useful to offer the person maintaining the project, even if it’s only the paragraph we wish we’d found at the top of the README.

If you work in legal or governance services, I’d love to hear about the example you’d have given me on Monday morning. I’m particularly interested in the things that are so blindingly obvious to you that you’d be slightly bemused to discover somebody had managed to build an entire application without taking them into account.

As for the subscription agreement, we now check that we can read the document before asking for the amount. We ran the same example again.

£125 is now, reassuringly, wrong.
