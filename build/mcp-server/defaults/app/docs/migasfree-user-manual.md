# fun with migasfree

## Preface

### Acknowledgments

Behind every project, there are people who make it possible—maintaining, encouraging, correcting, collaborating, supporting…

I would like to express my gratitude first to Eduardo Romero. He gave me the necessary encouragement to release the first version of migasfree, making this project visible on the Internet. He also made the first and only donation that migasfree has received (even though it was for a lost bet, I didn’t hold it against him, and it was very well received), allowing us to pay for a year of the [migasfree.org](https://migasfree.org) domain.

I am also grateful to [Jose Antonio Chavarría](https://github.com/jact), my companion in hardships (and joys). He has been and continues to be a cornerstone of migasfree. He has substantially improved the project by rewriting spaghetti code into good code , contributing ideas and solutions. He calms me down when I want to rush, and he is the guardian of migasfree’s simplicity.

-  A process known very locally as *chavarrización*.

To Jesús González for his commitment to creating work teams where people feel comfortable working.

To the entire User Support group of the Zaragoza City Council, and especially the Free Software team. It was a true pleasure to work with them, and they made me laugh every single day.

I would also like to thank Arturo Martín and Ignacio Sancho, from the [Vitalinux](https://docs.vitalinux.educa.aragon.es/) project, for their constant willingness to support any idea I propose, however unusual it may be, and for being the greatest enthusiasts of migasfree. Their dedication and trust make them very special people to me.

To [Thoti](https://thotigacias.blogspot.com/), for all his support and ingenuity. He’ll just as easily take a photo for this book as he will print the migasfree logo on a t-shirt, or surprise you with a unique and original wood-burned beer mug to be given as a prize at the [migascon 2022](https://migasfree.org/migascon-2022.html). Thank you for always being attentive to needs.

To Iker Ibarguren from [Pasaiako Udala](https://www.pasaia.eus/eu/), Rafael Gaioso from [Concello de Santiago de Compostela](https://santiagodecompostela.gal/es), Carlos González and Jordi Román from the [Universitat Autònoma de Barcelona](https://www.uab.cat/) for their translations into Basque, Galician, and Catalan. Eskerrik asko, grazas & gràcies.

To Gorka González for allowing me to write the [Success case of migration to GNU/Linux of the Pasaia City Council](https://migasfree.org/blog/2019/2019-03-11-zorionak-pasaia.html).

And finally, I want to express my gratitude to the entire Free Software community in general, for the valuable knowledge they have provided me and for their wonderful products that I use daily.

We always receive more than we give. Thank you from the bottom of my heart!

### About me

From a very young age, I felt a deep fascination for programming. It started with a small device called [ZX Spectrum](https://en.wikipedia.org/wiki/ZX_Spectrum).

As a young person, I was drawn to programming. I studied electronics, where I learned to program the [8751 microcontroller](https://en.wikipedia.org/wiki/MCS-51) in machine code.

I worked as an electronics technician in my early career, and shortly after, with the boom of personal computing, I started developing applications of all kinds.

I have worked as an employee, as an entrepreneur, as a freelancer, and finally as a civil servant in local administration, although in the meantime, I also learned how difficult it is to face the lack of employment.

I was part of the Free Software team of the Zaragoza City Council, where I developed and maintained AZLinux, the free desktop now used by 80% of municipal workers. This project, which gave rise to migasfree, has established itself as a benchmark for migration to Free Software in Spanish public administration, thanks to the tenacity of those of us who were part of this team.

Currently, my work at the Zaragoza City Council focuses on the automation of all kinds of processes, ranging from server and user management to working with containers, protocols, certificates, APIs, services, communication devices…

I continue to dedicate part of my free time to ensuring that migasfree keeps evolving, not just as software, but as a methodology that allows systems to “breathe” and adapt on their own.

I also enjoy listening to music, the smell of wet earth, and being made to laugh at any silly thing.

I also enjoy contemplating the sky on summer nights, silently repeating the names of the stars and constellations that my father taught me to recognize and locate in the firmament when I was a teenager: Vega, Altair, Deneb, Cassiopeia, the Big Dipper, the Little Dipper, Polaris… Doing so, I feel his presence still accompanies me, as in those days when, from the long and narrow balcony of the house, he would extend his arm to point with his index finger at a tiny point of light, barely visible through the haze of light pollution. “Altair, another of [the three beauties](https://en.wikipedia.org/wiki/Summer_Triangle)!” he would say, and then remain motionless, pointing, patient, while I struggled to locate that elusive flash with narrowed eyes.

In the same way my father did with me, I loved sharing with Jesús the little I remembered from my electronics studies when he was a small child: A LED!… A diode!… [A 555 integrated circuit](https://en.wikipedia.org/wiki/555_timer_IC), the electronic pill!, I would tell him while placing it in his little hand. Later, he would strive to plug the [arduino nano](https://en.wikipedia.org/wiki/Arduino_Nano) into a breadboard for the burgundy red papier-mâché star that would decorate the Christmas tree that year. While he tried, I waited patiently for him to get it right.

We name the stars and teach them to our children; we leave a little pile of silicon ash in their small hands, themselves made of ashes resulting from [stellar nucleosynthesis](https://en.wikipedia.org/wiki/Stellar_nucleosynthesis). We kindly spend our time… to clumsily, and with four hands, perch a papier-mâché red giant at the very top of the Christmas tree.

> “Something in us recognizes the Cosmos as its home. We are made of starstuff.”
> — Carl Sagan, Cosmos, 1980

Now Jesús is passionate about mathematics, especially [topology](https://www.youtube.com/watch?app=desktop&v=Qaa5nN_xzoE&t=0s); I thoroughly enjoy learning from him, but above all I adore his company.

Alberto Gacías, November 2024

### Author’s note

Some have criticized those of us who dedicate our time to producing free software. The argument claims that our contribution destroys jobs or prevents companies from doing business due to unfair competition. They claim to be tired of people who “work for free” and “take away” their livelihood.

I cannot agree. First of all, because [free software](https://www.gnu.org/philosophy/free-sw.html) is not an economic issue; rather, it simply raises a question of **freedom**.

I believe that obsolete business models must adapt and evolve into new ways of generating wealth, creating new relationships between producer and consumer. Business models based on free software often point us in the right direction, as they establish these new relationships and gain the trust and recognition of consumers, not precisely for economic reasons. Don’t companies want this for themselves?

Regarding the idea that producing something that others obtain for free does not generate jobs, I believe it is false. One only needs to look at how interconnection technologies, protocols, and accessibility services of the Internet have generated, and will continue to generate, countless jobs. I am convinced that the Internet would not even be a shadow of what it is today if these technologies had been patented, closed, and/or economically exploited.

I believe that the free software movement, together with others like [devolutionism](https://lasindias.net/indianopedia/Devolucionismo), represents a hope for Knowledge to be produced again by society and for society, in contrast to the Knowledge created, marketed, and controlled by certain organizations, which sometimes harms society.

### Structure

I. Fundamentals:

> In this first part, we will review Software Configuration Management. Understanding the basics of this Software Engineering process will give you an overview that I consider essential because this is precisely where migasfree is integrated.
> I will explain the difficulties that a desktop administrator will encounter and how they can be easily overcome, drawing on the experience gained in AZLinux.
> You will be able to learn about the history, features, and components used by migasfree.

II. Getting Started:

> Here, I will show you how to install and test a migasfree server and client with the minimum configuration so that you can see them in operation as soon as possible.

III. Administration:

> It will let you learn about both the migasfree client and server in more detail, delving into service orchestration, the web console, deployments, the client environment tools (client, agent, and visual catalog), the Windows environment, and master images (MGI and MCS).

IV. Production:

> It covers fleet analysis and the operational principles for real-world environments: data, inventory and topological analytics (visual fleet maps), high availability, sizing, backups, disaster recovery, and observability.

Epilogue

> A brief final reflection to close the main journey of the book.

V. Reference and Annexes:

> Gathers all quick technical reference material into a single block: advanced server and client settings, a cookbook of real-world solutions, the automation guide using the REST API, integration with artificial intelligence assistants (MCP), a CLI command cheat sheet, and the glossary of key terms.

### How to Read This Book

You do not have to read this book strictly linearly from the first page to the last. Depending on your goal and prior experience, you can follow the path that fits you best:

- **Quick start (hands on keyboard)**: read Chapter 1 to get oriented and jump straight to Part II (Getting Started) to spin up the lab and see migasfree in action; come back later to Chapters 2, 3, and 4 to ground the SCM theory.
- **Architectural view and technical evaluation**: walk through Part I (Fundamentals), review the server architecture in Chapters 9 and 10, and jump to Part IV (Production).
- **Operations and moving to production**: if you already know the basics of migasfree, head straight to Part III (Administration) and Part IV (Production), keeping V. Reference and Annexes close at hand.
- **Daily desk reference in the trenches**: use V. Reference and Annexes (Server Settings, Client Settings, Cookbook, REST API, AI Integration, CLI Reference, and Glossary) as your everyday manual.

### License and Copyright

> Fun with migasfree
> Copyright (C) 2013 - 2026 Alberto Gacías and contributors.
> Permission is granted to copy, distribute and/or modify this document
> under the terms of the GNU Free Documentation License, Version 1.3
> or any later version published by the Free Software Foundation;
> with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts.
> The full text of the license is available at
> [<https://www.gnu.org/licenses/fdl-1.3.html>](https://www.gnu.org/licenses/fdl-1.3.html).

### Links

#### Source Code

- [fun with migasfree](https://github.com/migasfree/fun-with-migasfree-v5/): source code of this book.
- [fun with migasfree examples](https://github.com/migasfree/fun-with-migasfree-examples/): packages, recipes, and hands-on examples used throughout the book.
- [migasfree-swarm](https://github.com/migasfree/migasfree-swarm/): production-grade container orchestration framework. It defines the Docker Swarm services, stacks, secrets, network layout, HAProxy configuration, and automated migration scripts to deploy migasfree v5 in high-availability environments.
- [migasfree-backend](https://github.com/migasfree/migasfree-backend/): the backend brain of migasfree v5. It provides the secure REST API responsible for client inventory ingestion, software repository construction, deployment scheduling, and device management.
- [migasfree-frontend](https://github.com/migasfree/migasfree-frontend/): flagship web administration console. It offers fleet operators a modern, responsive interface to manage servers, monitor synchronizations, register peripherals, and audit deployments.
- [project-templates](https://github.com/migasfree/project-templates/): official catalog of project templates for golden images (MGI). It lets you bootstrap complete operating system platforms (such as Debian or Ubuntu) with pre-defined deployments, stores, applications, and disk partitioning.
- [migasfree-client](https://github.com/migasfree/migasfree-client/tree/REST-API): standard client running on managed computers. It runs periodically (or on demand) to synchronize local system attributes, package selections, peripheral drivers, and security updates with the server.
- [migasfree-agent](https://github.com/migasfree/migasfree-agent/): endpoint remote-support agent. It maintains persistent, secure WebSocket tunnels to the relay server, enabling authorized administrators to open remote sessions (SSH, VNC, RDP) without complex firewall configuration.
- [migasfree-connect](https://github.com/migasfree/migasfree-connect/): administrator’s local tool for launching remote tunnels. It connects to the migasfree manager to query active computers and open SSH, VNC, RDP, or direct command sessions over mTLS tunnels (encrypted with certificates at both ends).
- [migasfree-play](https://github.com/migasfree/migasfree-play/): desktop graphical frontend for the client. Running in the end user’s desktop session, it lets users install catalog applications, manage printers, and inspect system update logs from a simple visual interface.
- [migasfree-clone-system](https://github.com/migasfree/migasfree-clone-system): lightweight Alpine Linux-based utility (MCS) designed for rapid operating system image cloning and deployment. It includes a Text User Interface (TUI) to download and clone golden images over the network or from USB in BIOS and UEFI environments.
- [lshw-windows-emulator](https://github.com/migasfree/lshw-windows-emulator/): hardware inventory utility for Windows. It emulates the behavior of the GNU/Linux `lshw` tool using the Windows Management Instrumentation (WMI) interface to send detailed hardware profiles to `migasfree-client`.
- [windows-package-tool](https://github.com/migasfree/windows-package-tool): package management system (PMS) built specifically for Windows. It provides a command-line package manager similar to APT or DNF that facilitates verified application installations, updates, and removals.

#### Web and Community

- [Website](https://migasfree.org/): official portal of the migasfree project with documentation, news, and downloads.
- X (formerly Twitter): [@migasfree](https://x.com/migasfree), [@albertogacias](https://x.com/albertogacias).

## I. Fundamentals

In systems administration, challenges are constant. From configuration management and security patch deployment to resource optimization, incident resolution, or auditing, administrators must adapt to an insecure and complex environment, full of incompatibilities and continuous changes.

Mastering **Software Configuration Management** (SCM), a fundamental process in Software Engineering, is crucial for both developers and systems administrators. This process ensures that software is developed, maintained, and delivered in a controlled, precise, and organized manner, reducing errors and guaranteeing the traceability of all changes. Furthermore, it allows for the systematic management of versions, configurations, and modifications of software items throughout their entire lifecycle.

The history of SCM dates back to the 1950s when it was initially applied to hardware development. As software complexity grew, so did configuration management techniques and tools. Thus, SCCS appeared in 1972. Later came CVS in 1986 and Subversion in 2000, both tools largely replaced today by distributed systems. Starting in the 2000s, tools such as [Git](https://git-scm.com/) emerged in 2005, which is currently the de facto standard.

We currently cannot conceive of software development without Continuous Integration (CI) and Continuous Deployment (CD), processes that emerged in the late 1990s, but it was not until the early 2010s that they became popular. Since then, tools have evolved significantly, integrating seamlessly with code repositories such as [GitHub](https://github.com/) and [GitLab](https://about.gitlab.com/).

**migasfree** emerged influenced by these ideas and trends. It is a solution that simplifies software deployment and configuration management in large and complex environments, delivering and controlling software along with its configurations so that it deploys them automatically right where they are needed.

In this first part, we will talk about SCM and explore the history behind migasfree, its most relevant features, and the components that have made migasfree a sort of “rara avis” in the systems management field. And I say “rara avis” because in contrast to other “birds”, migasfree invents nothing, but simply makes use of the greatest contribution that Free Software has made to the Software Industry: package management systems.

I want to offer you not only a technical guide, but also inspiration to generate and embrace change in your day-to-day work.

Shall we start?

## Introduction

Hi. I’m Alberto Gacías. Welcome to the first chapter of “Alberto Gacías presents fun with migasfree”. Over the next few pages, we are going to explore the dynamic world of migasfreelogy together.

-  Recalling Sheldon Cooper in “Fun with Flags” in The Big Bang Theory series.

### Target Audience

If you administer workstations or servers and are tired of repeating changes by hand, losing track of what is installed on each machine, or fighting scripts that fail halfway through, this book is for you.

Here we walk through migasfree from start to finish: from the core concepts to running a real fleet in production. Because the documentation evolves alongside the software, if you downloaded this copy some time ago, it is always worth checking the latest version so you don’t miss recent improvements. Whether you manage thirty computers or ten thousand, the method works the same way.

### What is migasfree?

In a few words: **a deployment manager**.

[migasfree](https://migasfree.org) specializes in the automated and centralized deployment of applications and configurations across a fleet of computers, optimizing the process and eliminating the complexity of managing them manually.

To understand it better, imagine that migasfree acts like a **smart logistics and delivery system** that transports your **packages** (applications and configurations) right to the door of each of your **computers**. Like an automated delivery fleet, it does not just ship boxes in bulk: it inspects the profile of each recipient, selects exactly what each workstation needs, and plans the ideal delivery time to guarantee an efficient, orderly supply without saturating the network.

The secret to such **delivery precision** lies in the **attributes**, the authentic **DNA of each computer**. These attributes are obtained through **formulas**—small programmable code snippets that run on the client—allowing each computer to communicate its specific profile and automatically receive the exact configurations it needs.

This is the philosophy we applied in [AZLinux](http://zaragozaciudad.net/azlinux/), the free desktop migration project at the [Zaragoza City Council](http://zaragoza.es), where migasfree became indispensable. After years of experience, I am convinced it is a very solid and pragmatic solution for managing GNU/Linux and hybrid fleets with elegance and efficiency.

### What does it do?

Migasfree uses native packaging systems to apply every change on computers in a controlled, auditable, and repeatable way. Instead of firing off loose scripts blindly, it turns every adjustment into governable software from a single point:

- **Centralized administration and customization**: Deploy applications, updates, and system or user configurations through packages, avoiding manual changes that end up causing drift across machines.
- **Scheduled and segmented deployments**: Decide what reaches each workstation according to its attributes and in which time window or stagger it gets installed, without saturating the network.
- **Hardware and software inventory**: Automatically collect the physical components and the catalog of installed packages across the entire fleet.
- **Printer management**: Automate printer installation, replacement, and assignment based on the location or profile of each computer.
- **Errors versus programmable faults**: Centralize the **errors** returned by the package manager during synchronization and also let you program **faults**—small checks executed on the client to detect anomalous conditions (such as a nearly full disk or a stopped service) before the user calls support.
- **Self-service catalog**: Give end users a graphical storefront (`migasfree-play`) to install or uninstall applications authorized by the organization without needing administrator privileges.

Migasfree automates repetitive work on your endpoints so you gain visibility, control, and integrity across your entire fleet.

### How does it work?

The idea that makes migasfree a powerful tool is simple.

In a standard GNU/Linux system, such as one you might install at home, the configuration of the repositories accessed by the package manager is **static**—that is, it does not usually change once configured.

For example, in a distribution like Debian, repositories are configured in files like `/etc/apt/sources.list`. In a standard environment, this repository definition remains practically unchanged over time.

```text
$ cat /etc/apt/sources.list

deb http://deb.debian.org/debian trixie main non-free-firmware
deb http://security.debian.org/debian-security trixie-security main non-free-firmware
deb http://deb.debian.org/debian trixie-updates main non-free-firmware
```

However, in a GNU/Linux system with the migasfree client installed, the repository configuration is **dynamic**. On each synchronization, the client sends its **attributes** to the server, which immediately calculates which sources and actions correspond to that specific workstation.

The client immediately reconfigures its software sources by combining two levels:

- **External repositories**: Official sources of the distribution or external providers, with traffic optimized through the **cache** provided by migasfree.
- **Internal repositories**: Generated by the migasfree server from the software we upload to the platform (both our own packages and third-party ones that lack an online repository).

Finally, the client performs the appropriate upgrades, installations, or uninstallations relying on the operating system’s own native package manager. And although the example above starts from Debian, this same dynamic repository model also extends to other GNU/Linux distributions (RPM, Pacman, APK) and to Microsoft Windows workstations via `WPT` (Chapter 17).

This approach allows the infrastructure to stop being a rigid set of machines and instead adapt continuously and automatically to the characteristics and changes of each workstation.

Such a simple idea completely changes your day-to-day work: you stop chasing machines by hand and focus on just two things—preparing the change cleanly inside a package and deciding which machines should get it. The server handles the rest on every synchronization.

#### A real-world example: the “devil’s card”

To show you how it changes the way administrators work, let me tell you about an experience from the early days of the migration from Windows to AZLinux, when migasfree did not yet exist.

One of the problems we faced was with a very old graphics card model. To avoid failures, we had to place a special configuration file in a specific path. Every time we found a computer with that card, the situation was usually as follows:

> - “Hey, what did we need to do with the strange graphics card?”
> - “I don’t remember. It’s documented somewhere. Look it up.”

Does that sound familiar? I’m sure it does.

One of our first packages was, precisely, the configuration for that graphics card. Simply installing it solved the issue. Although the question had changed, the underlying problem was still there:

> - “Hey, what was the package for the strange graphics card called? I need to install it.”
> - “I don’t remember. Look it up.”

Although we had made significant progress by avoiding manual file creation, which is error-prone, there was still work to be done on this matter.

When we started using migasfree, we configured it so that any computer with that “devil’s card” would automatically have our package deployed. In this way, we eliminated the problem at its source: there was no longer any need to search or remember anything.

Since then, we focus on **solving** the issue raised by **packaging the software change** and **automating its deployment**. We forget about the rest, because we know migasfree will do it.

Every time I tell it, it reminds me of this phrase commonly attributed to Einstein: “An intelligent person solves the problem; a wise person avoids it.”

### Summary

migasfree does not reinvent the wheel: once the change is packaged, it **automates its deployment**, allowing operating systems to adapt on their own.

I invite you to join this journey through the theory and practice of migasfree, from the fundamentals to operating a production fleet: we will start in Chapter 2 (Software Management) by laying down the foundations of SCM and seeing why the native package is the key to governing thousands of computers without losing control. Are you in?

## Software Management

> > Nothing is permanent except change.
> > — Heraclitus of Ephesus.

We are used to periodically updating our applications: systems quickly become obsolete, new technologies appear, bugs are resolved, and new needs emerge. No matter what stage of the system’s lifecycle we are in, the system will change, and the desire to change it will persist throughout its entire lifecycle.

-  First Law of Systems Engineering, Software Configuration Management, Bersoff, Henderson & Siegel, Prentice-Hall, 1980.

That is why software change is both **inevitable** and **desirable**. It is inevitable because we make mistakes and need to fix them (**corrective** changes). And it is desirable because we want to add features or improve what you already have running (**evolutive** changes).

The trouble is that changing things without order breeds **chaos and uncertainty** from the moment you design a system until you maintain it in production. That is where **Software Configuration Management** (**SCM**) comes in: a Software Engineering discipline that identifies every piece of your system, tracks its history, and governs every modification so you never lose integrity along the way.

In this chapter, you will see how to manage software without losing your mind: you will learn the principles, processes, and tools that keep an entire fleet under control from its foundation down to every update.

### Software Configuration

At any given moment, your system is a concrete snapshot of pieces fitting together. We call that snapshot **Software Configuration** (**SC**): source code, binaries, libraries, scripts, manuals, configuration files, and test data.

Building on that foundation, **SCM** ensures that every change, version, or variant stays tracked and controlled with no nasty surprises. Its scope covers four fronts you will need to watch in any serious project:

- **Version control and tagging** for every system component and configuration.
- **Dependency management** across modules, packages, and libraries.
- **Change tracking** across all project assets.
- **Automation** of testing, integration, and deployment.

Now, here is a key nuance for you as a systems administrator: **SCM does not end when a vendor publishes a release**. Operating system distributions manage their own SCM with remarkable rigor right up to the moment they release a package, and then they stop. You are the one who needs to extend that same control all the way to the last workstation and server in your organization, making sure every change lands exactly where it should and under the expected conditions.

In practice, taking that leap means leaving behind the **imperative** approach (firing off step-by-step scripts while crossing your fingers that nothing fails halfway) and embracing a **declarative** model. In that model, you define the “desired state” of your computers, and SCM—backed by tools like migasfree—makes reality converge on that definition.

Think about a very everyday example. Imagine you manage thirty computers in a classroom and decide to edit `/etc/hosts` by hand or add a network setting by connecting via SSH one by one. On day one everything works great. Three months later, four machines have been reinstalled, two have a different tweak applied in a hurry by a colleague, and nobody remembers which file version belongs on each workstation. That silent configuration drift is what you avoid with a declarative approach: the PMS ensures which packages and versions converge across the fleet, and if someone alters a file by hand outside a package, you can catch it with a proactive *Fault* or fix it by deploying a new revision.

### Integrity

When we talk about **integrity** in SCM, we mean something very concrete: being able to trust what is installed on your machines. It means your code, packages, and configurations are complete, have not been tampered with outside your workflow, and can have their history rebuilt or rolled back at any time.

To uphold that integrity over time, you need four pillars:

- **Version control:** records what changed, when, and by whom, letting you roll back whenever an update goes sideways.
- **Protection against unauthorized changes:** only authorized people or workflows can touch configurations or code, leaving an audit trail of every intervention.
- **Reproducible builds:** from the same source code and build rules you always get the exact same artifact—no more “it works on my machine.”
- **Auditability and traceability:** any change in production can be traced straight back to the request or incident that triggered it.

Without that traceability, any security audit or major outage turns into digital archaeology: you end up checking modification timestamps in `/etc` and asking in team chat who touched which server on Friday afternoon. When every modification travels signed and linked to an approved change, the question shifts from “what on earth broke this?” to “let’s inspect the latest change deployed to this group.”

### Idempotency

If you want your SCM process to scale from ten computers to ten thousand without driving you crazy, it must be **idempotent**. An idempotent operation produces the exact same result whether it runs once or repeats five times due to a network drop or a midday reboot. That guarantees retrying a deployment never leaves side effects or corrupted state behind.

### Change Control

In software engineering (standards such as IEEE 828 or SWEBOK), SCM spans four classic areas: **configuration identification** (repositories, packages, and baselines), **change control**, **status accounting** (knowing which version is installed everywhere), and auditing. In this book we use the practical label **Change Control System** (CCS) specifically for the second area: the operational workflow that decides **how you handle each concrete change**, from the moment someone opens a ticket until you confirm it has been applied without breaking anything.

Put differently: they are not rival disciplines. **SCM** defines your workshop rules and where every part is stored; **CCS** (which lives inside SCM) sets the protocol you follow whenever someone requests a change, so nobody rushes an untested patch into production.

|               | **SCM**                                                   | **CCS**                                            |
|---------------|-----------------------------------------------------------|----------------------------------------------------|
| **Purpose**   | Manage complete configurations and versions               | Manage specific changes                            |
| **Scope**     | All artifacts                                             | Change requests and approval                       |
| **Process**   | Identifies, tracks, and manages project components        | Evaluates, approves, and applies changes           |
| **Timeframe** | Continuous management of the entire software lifecycle    | Cycle of a specific change from request to closure |
| **Changes**   | Tracks the impact of changes on the overall configuration | Manages the processes to make changes              |

If you want your systems to keep their integrity whenever you touch anything, distill the process into four practical rules: review and approve before deploying, assess impact and prior dependencies, link every change to its ticket or issue, and test first in a lab or on a pilot group.

### CCS Tools

In practice, you will combine four types of tools depending on the stage of the lifecycle:

- **Version Control (VCS):** Git (the current standard), or classic tools such as Subversion and Mercurial, to record and revert changes in source code and your packaging recipes.
- **CI/CD:** GitLab CI, Jenkins, or CircleCI to build and validate changes automatically.
- **Project and Issue Trackers:** Redmine, Jira, Azure DevOps, or Trello to receive and document change requests.
- **Configuration Management and Deployment:** Ansible, Chef, Puppet, or **migasfree**, which builds directly on the operating system’s Package Management Systems to carry every change out to the very last machine with full traceability.

### SCI

Before walking through the change control phases, we need to establish one key piece: the SCI (*Software Configuration Item*). That is what we call any unit of work placed under control throughout its lifecycle. To qualify as an SCI, an item must be **identifiable** by a unique name, **controlled** across versions, **traceable** in origin and evolution, and **versionable** over time.

Look at how Free Software projects work on the Internet: they build programs by managing hundreds of SCIs of every kind (`.c`, `.py`, `.png`, `.txt`…) inside a Git repository like the [Firefox source code](https://searchfox.org/firefox-esr128/source/).

Now compare that with what maintainers of a GNU/Linux distribution (Debian, Ubuntu, Fedora, Red Hat) do. They take that source code, compile it, and adapt it to the system, yet **they work with a single type of SCI: the package**, as you can see in the [packages released by Debian](https://ftp.debian.org/debian/pool/main/f/firefox/) for Firefox.

When you talk to administrators who still deploy by firing off loose *scripts*, almost all of them hit the same wall sooner or later: a command works on the test box, then fails halfway across forty computers in Building B because a dependency was missing or a library version drifted. Reducing software and its configuration to **a single type of SCI—the package**—cuts that problem off at the root through Package Management Systems (PMS).

Architecturally, this turns the package repository into your **Single Source of Truth** (**SSoT**). Any file or configuration you drop onto disk by hand outside that repository is, for SCM purposes, invisible or a direct breach of system integrity. If a colleague edits a setting directly on disk without going through a package, it will remain outside the inventory, will not replicate across the rest of the fleet, and will be lost when the package is updated or the machine is reinstalled.

### CCS Process

To make change control work in your daily routine without slowing you down, the CCS process relies on three chained activities:

- Change request.
- Change.
- Release.

#### Change request

This is the entry gate: the formal proposal to add, fix, or modify something in your system. A good request identifies which **SCI** changes, why it is being modified, its impact and rollback plan, its priority, and the link to the original issue.

A tip from the trenches: **scale the level of bureaucracy to the risk of the change**. You do not need a ten-page dossier to change a minor parameter already versioned in Git; it is enough to identify the affected SCI, assess its feasibility (approve, reject, or defer), and prioritize it.

#### Change

Once the request is approved, you modify the SCI in Git or in your packaging recipe, run technical tests in the lab (unit, integration, or test-machine checks), and update the change record before producing the new release.

#### Release

**Release** consists of publishing the **new version of the SCI** in an accessible store or repository so machines can download and install it. It is worth separating two steps that are often conflated:

- **Release:** making the new version available and verified in a repository (*putting the package on the shelf*).
- **Deployment:** actually installing and activating it on target machines (*delivering it to the customer’s door*).

To see how this plays out in your day-to-day work, imagine security asks you to install a new corporate root certificate and adjust the proxy on all office computers:

1. **Change request:** someone opens a ticket stating which computers need the certificate, why (access to a new internal portal), and the target deadline.
2. **Change:** you update the corporate certificates package in Git, add the line to your packaging recipe, build a new revision, and verify on your test machine that browsers trust the new certificate without breaking the old ones.
3. **Release and deployment:** you upload the package to the corporate repository and assign it to the office group; your pilot group converges first and, once you confirm no one loses access, you roll it out to the rest of the fleet (relying on prior baselines, access control, and periodic audits).

Six months later, if someone asks why that certificate is sitting on machine 42, you have the exact answer in seconds: package version, deployment date, who approved the change, and which ticket originated it.

### Package Management Systems

A PMS (*Package Management System*) is the piece that lets you install, update, configure, and remove software in an orderly way on an operating system. Although they were born and matured on GNU/Linux and servers, similar approaches exist today across almost every environment.

Every PMS rests on three pieces working together:

1. **Repository:** the centralized store where packages live alongside their metadata (versions, signatures, and dependency lists).
2. **Package manager:** split into two layers:
   - **Frontend:** the tool you talk to (via CLI or graphical interface) to search, install, or update software while resolving network dependencies.
   - **Backend:** the low-level engine that unpacks files, runs internal package scripts, and keeps the local database up to date with everything installed on the machine.
3. **Package:** the compressed archive containing the software, its configuration files, and the strict or recommended dependencies it needs to run.

The three most representative examples in GNU/Linux environments are:

- APT (*Advanced Package Tool*): the standard across the Debian family (Debian, Ubuntu, Zorin OS, Linux Mint…) for `.deb` packages.
- **DNF / YUM**: common across the Red Hat family (Red Hat, Fedora, Rocky Linux, AlmaLinux) for `.rpm` packages.
- **Pacman**: native to Arch Linux and its derivatives for `.pkg.tar.zst` packages.

If you ever compiled software by hand before systems like [Debian](https://www.debian.org/) and its [Advanced Package Tool](https://salsa.debian.org/apt-team/apt) (APT) existed, you will remember the ordeal of hunting down missing libraries one by one. PMS changed the rules of the game: they centralized repositories, automated dependency resolution, brought security updates down to a single command, and added digital signatures to verify the authenticity of every package.

However, as we hinted at the start, distributions stop at your organization’s front door: they release packages into their repositories, but they do not govern what gets deployed to your classrooms, offices, or servers, nor do they audit the real state of your fleet. That is where **migasfree** steps in, extending that exact same guarantee of integrity and traceability all the way to every endpoint.

[Ian Murdock](https://en.wikipedia.org/wiki/Ian_Murdock), Debian’s founder, famously pointed out that Free Software’s greatest gift to the industry was the packaging system (package, repository, and manager). And rightly so: the manager enforces dependencies while the backend database gives you an exact audit of what lives on every machine.

> **IMPORTANT:** **migasfree does not reinvent the wheel**: on GNU/Linux it leverages the operating system’s native PMS and coordinates them from a central point without inventing proprietary formats; on Windows, where no comprehensive OS package manager exists, it provides `WPT` as a pragmatic adapter.
>

#### Package manager

Whenever you run a command to install or update something, the package manager fetches metadata from the configured repositories, stores it in a local cache, and computes the exact graph of changes before touching the disk.

##### What it does for you every day

Instead of moving files around blindly, the manager handles five critical operations in one sweep:

- **Installation with transitive dependencies:** you ask for an application and the frontend automatically calculates and installs every library it needs (and the libraries those libraries need), avoiding version conflicts.
- **Coordinated upgrades:** it compares what is installed in the local backend against the repository, downloads new versions, swaps out old files, and keeps the system consistent.
- **Clean removal:** it removes the package’s files, flags or cleans up dependencies that are no longer needed, and updates the local database so no orphan clutter remains.
- **Local install and rollback (\*downgrade\*):** it lets you install a standalone `.deb` or `.rpm` when it is not yet on the network, or roll back to an earlier version if an update breaks something.
- **Cryptographic verification:** it checks the repository’s digital signatures before executing a single installation script.

Think about what this saves you in a real crisis. Imagine you update a graphics library on your office laptops and, the next morning, the digital signature application stops launching. If you had copied libraries by hand, you would be hunting for which file you overwrote yesterday; with a PMS, by contrast, you see the exact history of what was updated, pin the conflicting version, or perform a clean rollback (*downgrade*) to the previous revision without brutally forcing dependencies (like the dreaded `--force-all`). In the packaging lab of Chapter 7, you will see these *frontend* (`apt`, `dnf`) and *backend* (`dpkg`, `rpm`) commands in action on a real machine, and you have the per-family quick guide in the PMS Reference annex.

#### Repository

A repository is the **Single Source of Truth** from which your computers download software and metadata indexes. If it is not in the repository, as far as your package manager is concerned, it does not exist.

##### Typology and protocols

Depending on who maintains them and for what purpose, you will work with three types of repositories:

- **Official:** maintained by the distribution itself (Debian, Ubuntu, Fedora) with the highest guarantee of stability.
- **Community:** maintained by the community (PPA, EPEL, AUR) for newer or specialized software.
- **Private or corporate:** your very own repositories, where you publish internal applications, configuration packages, and organization-specific policies.

To serve them, clients normally use **HTTP / HTTPS** (the network standard, fast and encrypted with TLS) or the local `file:///` protocol over local folders or NFS/SMB shares—handy in labs or air-gapped networks without Internet access.

##### Lifecycle and security

A repository’s reliability rests on three practices:

1. **Index regeneration:** every time you add or remove a package, the indexes are recalculated so clients know which versions and dependencies exist before downloading binaries.
2. **Signatures** (GPG): the repository signs its metadata with asymmetric keys to thwart *man-in-the-middle* spoofing attacks; clients reject any change that fails verification.
3. **Corporate control:** in production you will combine priorities (*pinning*), local mirrors, or HTTP caches (such as `apt-cacher-ng`) so hundreds of computers synchronizing at once never saturate your WAN link.

Look closer at that last point: imagine a school or branch office with a thousand computers powering on at eight in the morning right after you publish an update to your corporate browser or a kernel security patch. Without an internal mirror or intermediate cache, all thousand machines will try to pull the same package over the Internet link at once, knocking the whole site offline. Splitting repositories by stage (say, a testing store and a stable store) also lets you validate every new package on ten machines before opening it up to the remaining nine hundred and ninety.

#### The package

Inside a PMS, the **package** is the sealed box bundling everything needed to install and configure an application or system tweak with no loose ends.

##### Content of a package

Every package combines three distinct building blocks:

- **Essential files:** executable binaries, documentation, and configuration files.
- **Detailed metadata:** name, version, architecture, author/packager, origin repository, description, and required or recommended dependencies.
- **Lifecycle scripts:** small hooks (*preinst*, *postinst*, *prerm*, *postrm* in Debian, equivalent to `%pre`, `%post`, `%preun`, and `%postun` in RPM) that prepare the environment before or after installing, updating, or removing the package. For example, a well-crafted *postinst* script reloads a service after dropping its config into `/etc/`, refreshes certificate caches with `update-ca-certificates`, or rebuilds the system font index; and a *postrm* cleans up symlinks or temporary jobs on removal, leaving the machine just as clean as before.

##### Release (Software Management)

In a GNU/Linux distribution, the **maintainer** is the person who compiles the program, declares its dependencies, checks that it follows system standards, applies security patches, and publishes it to the repository so you can install it with a single command.

That is the exact same role you will take on for your own corporate packages—even when they are as simple as wrapping a configuration file or a desktop shortcut. And there is one golden rule worth engraving in stone:

> #### NOTE
> If you are used to installing programs with the classic “./configure, make, install”, be aware that you are breaking change integrity because the backend database is never updated by that procedure. When you compile and drop a binary straight into `/usr/local/bin`, your PMS has no idea it exists: it cannot patch it when a critical security flaw hits, cannot spot conflicts with system libraries, and cannot cleanly uninstall it months later. Anything that bypasses the package manager or backend falls outside your change control.

#### Multiple package managers

On many modern distributions, several managers coexist on the same machine, such as APT and Snap on Ubuntu. Convenient as that may seem in the short term, for SCM it introduces very real day-to-day support friction.

Picture a browser like Firefox installed both ways—or by mistake via APT on some workstations and Snap on others in the same office: user profiles live in different paths, sandboxed packages often ignore corporate certificates, proxy variables, or desktop themes, and the first launch after login is noticeably slower while compressed images mount. For your support team, that means duplicating troubleshooting, update policies, and vulnerability tracking.

If you want a predictable, auditable fleet, set clear usage policies and stick, whenever possible, to **a single primary package manager** on each platform.

#### Windows

It helps to distinguish between a full OS-level PMS (such as APT or DNF) and Windows tools like **Winget**, **Chocolatey**, or **Scoop**, created primarily to automate user-application installers. On Windows you also deal with disparate formats (MSI, EXE, MSIX, ZIP) with their own silent switches (`/qn`, `/S`, `/VERYSILENT`), UAC prompts, and private DLLs bundled inside each installer.

That is why in hybrid fleets you need a layer that wraps those installers into versioned packages and audits what succeeded or failed using the same language as your Linux workstations. In Chapter 17 (Windows Environment), you will see how migasfree adapts this model to Windows realistically.

### Continuous Integration and Continuous Deployment

**Continuous Integration** (**CI**) means building and testing every change automatically and frequently to catch bugs as early as possible. From there, the acronym **CD** covers two distinct levels of automation that are worth keeping separate:

- **Continuous Delivery**: the package is built, tested, and ready in the repository, while an administrator decides via manual approval when and to which group it moves to production.
- **Continuous Deployment**: every release that passes automated tests goes straight to production automatically, with no human intervention.

**CI/CD** fits inside the **DevOps infinity loop**, a full eight-phase cycle where **CI** covers *Code → Build → Test*, **CD** covers *Release → Deploy*, and planning, operations, and monitoring close the loop by feeding the next iteration with improvements or patches.

#### Phases of the DevOps Cycle and CI/CD

1. **Plan:** you define what is changing, prioritize tasks, and agree on scope with your team.
2. **Code:** you write the code or package files in isolated branches under version control (Git) and review changes before merging.
3. **Build:** you compile or package the artifact cleanly and reproducibly inside a controlled environment.
4. **Test:** you run automated checks (unit, integration, or container install tests) to catch defects before going live.
5. **Release:** you tag the validated version and publish it to the corresponding repository.
6. **Deploy:** you deliver the new version into production (or staged computer groups) through automated pipelines.
7. **Operate:** you keep the service or software running smoothly in production, managing load, resources, and access.
8. **Monitor:** you measure performance, collect logs, and audit that the real state of your computers matches the desired state; any drift opens the next turn of the loop.

Even though these eight phases may sound like application development, they fit systems administration like a glove. In Chapter 3 (Centralized Management), you will see how to bring this workflow to production by automating the building, uploading, and delivery of corporate packages with GitLab CI/CD.

### Summary (Software Management)

If you take away just one idea from this chapter, make it this: change is going to happen anyway, and packaging it as your single SCI while relying on the operating system’s native package manager is what separates an auditable fleet from an irreproducible mess.

With SCM and change control (CCS) theory in place, in Chapter 3 (Centralized Management) we will bring it down to a real fleet: configuration layers, dynamic attributes, and controlled releases.

## Centralized Management

> > In everything that surrounds us and in everything that moves us, we must observe that chance plays a part.
> > — Anatole France.

In the previous chapter, we discussed SCM and how GNU/Linux distributions use the package management system to guarantee integrity against change.

If you have a home desktop computer, all the changes produced and released by various projects—and packaged and released by your GNU/Linux distribution—will be conveniently installed simply by commanding the package manager to update your system.

However, in an organization where desktops need to be managed, this is not enough; let us see why.

### Customization

The first major challenge you will face is customization.

Imagine you have to migrate and manage 1,000 machines to GNU/Linux, and you have an NTP service on your network requiring all your desktops to keep their time synchronized with it.

You are going to have to customize the NTP client on all your desktops.

A rudimentary method often used is to install a GNU/Linux distribution on a computer from a DVD, edit the NTP client configuration file, and configure the IP (or DNS name) of the server hosting the NTP service. Afterwards, you can create a hard drive image using a cloning system like [Clonezilla](http://clonezilla.org/) and clone the machines one by one using that image.

With this method, the initial customization resides within that image, but let us keep imagining…

One day, halfway through the migration, you receive an email reading:

> Alberto: The NTP service will be decommissioned as of the 10th. In its place we will have a new service called QueHoraEs, which is much better because…

At this point, you will already be thinking about the 400 machines you have migrated and putting your hands to your head, because it is obvious that this customization method is inadequate.

> #### NOTE
> Initial customization is very easy to perform, but a change in customization can happen at any time, and you must be prepared to handle it.

#### Systems Management Systems

Fortunately, there are tools known as **Systems Management Systems** ([Systems Management Systems](https://en.wikipedia.org/wiki/List_of_systems_management_systems)) that can assist us in desktop administration.

Some of these Systems Management Systems focus on querying the state of machines, such as [Nagios](https://www.nagios.org/), while others allow automating tasks by running code on machines centrally, such as [Zenworks](https://en.wikipedia.org/wiki/ZENworks), [Landscape](https://ubuntu.com/landscape), [Chef](https://www.chef.io/products/chef-infra), [Puppet](https://www.puppet.com/), [CFEngine](https://cfengine.com/), [Ansible](https://www.ansible.com/).

Classic network management manuals often refer to the ISO [FCAPS](https://en.wikipedia.org/wiki/FCAPS) model (*Fault, Configuration, Accounting, Performance, Security*). Translated into day-to-day systems work, migasfree covers three concrete fronts for you: detecting breakdowns, errors, and faults (**Faults**), keeping the hardware and software inventory up to date alongside packages and configurations (**Configuration**), and maintaining the historical log of synchronizations, usage, and change auditing (**Accounting**).

A typical operating example of a Systems Management System incorporating *Configuration* tasks would use a language specifying what state machines should reach, rather than how to get to that state. In our case, it would look something like this:

- ensure package ntp-client is uninstalled,
- ensure package quehoraes-client is installed,
- ensure that the quehoraes-client configuration file is identical to the one on the server.

Some classic *pull*-agent managers (such as Puppet, Chef, or CFEngine) follow a model where clients periodically connect to the server to download their desired state and execute it using their own interpreter. Other tools, like Ansible, operate by default in an agentless *push* mode over SSH (though they offer optional modes such as `ansible-pull`).

In this context, **migasfree** takes a different approach built on the native package manager. Compared to tools based on standalone *playbooks* or recipes (which also offer Git control and auditing via platforms like PuppetDB, Foreman, or AWX), migasfree provides transactional atomicity, native dependency handling, a local database auditable with `dpkg` or `rpm`, and natural tolerance for laptops with intermittent connectivity. The trade-off is requiring upfront discipline to package every persistent change instead of running ad-hoc tasks over SSH. In Chapter 4 you will also find an honest comparison of when to choose migasfree—and when not to—versus Ansible, Puppet, Salt, MDMs, and immutable operating systems.

> #### NOTE
> **The Declarative Convergence Model**
> Unlike traditional scripts that execute commands sequentially, migasfree operates under a **declarative model**. You do not have to define *how* to change the system, but simply *what* its **Desired State** should be.
> `migasfree-client` handles convergence: it downloads metadata from the server, compares it against the machine’s **Current State**, calculates the difference (the **Delta**), and converges the graph of **packages, versions, repositories, and printers**. Unlike agents such as Puppet or CFEngine, the PMS does not rewrite an `/etc` file on every run if someone edits it by hand after installing the package; if someone breaks a local setting, in migasfree you detect it with a *Fault* or fix it by publishing a new package revision. This guarantees idempotency at the package level: no matter how many times a machine synchronizes, the outcome remains predictable.

#### Packaging Customization

In AZLinux we use another approach: we always package customization.

To apply these adjustments, you can include your own configuration files or idempotent scripts (in Bash, Python, or **Ansible** *playbooks*) inside a package. Putting them in a package brings versioning, digital signatures, controlled distribution, and central tracking in the backend, though it remains your responsibility to write internal scripts (`postinst`, `prerm`) so they can run repeatedly without side effects.

In the case of the “QueHoraEs” client, we would create the package `azl-quehoraes-client`  with the following information:

- Dependencies: `quehoraes-client`
- Obsoletes / Conflicts: `ntp-client`
- Dedicated *drop-in* file included in the package: `/etc/quehoraes.d/10-azl-server.conf` containing the corporate server address, avoiding forcibly editing in `postinst` the configuration file owned by the official `quehoraes-client` package.
- In `postinst`, we simply reload the service so it picks up the new configuration (and if an older application only supports a single monolithic file without `.d` support, the clean way to replace it without conflicts is via `dpkg-divert`, as you will see in Chapter 8).

-  In AZLinux we use the “azl-” prefix followed by the name of the package we want to customize, facilitating searches and allowing us to filter between our organization’s packages and the rest.

Done! This guarantees truly clean installation and removal by leveraging your GNU/Linux distribution’s package management system: when you uninstall `azl-quehoraes-client`, `/etc/quehoraes.d/10-azl-server.conf` disappears and the base package cleanly regains its original behavior.

Once our customization is packaged, making any subsequent change to it becomes relatively straightforward. However, creating a package from scratch to customize a GNU/Linux distribution is not so simple—not so much because of package creation itself, but because customization requires sufficient knowledge of the GNU/Linux system and of the application being customized.

If you run a loose *script* over SSH, the system keeps no record of which files it touched, and a few months later nobody knows what is left on each machine. By putting that exact tweak inside a package (`.deb` or `.rpm`), you gain three immediate advantages:

1. **Clean installation and removal:** The package manager knows which files belong to that package; if you uninstall or replace it, it removes everything leftover without leaving junk behind.
2. **Signed and versioned packages:** Every version carries a digital signature and integrity check, so you know the file has not been corrupted or tampered with.
3. **Instant inventory right on the machine:** With a single `dpkg` or `rpm` command, you can check in seconds which exact version of your configuration is applied on that computer.

   > **NOTE:** Packaging customization ensures system integrity against change.

   Notice that no Systems Management System is required to install this customization. You only need the Package Manager, and that is always available on any GNU/Linux distribution.

#### Customization Levels

Applications usually provide two levels of customization:

> * **User level**: individual settings that each person stores in their own home directory.
> * **Operating system level**: global settings that apply to every user on the machine.

Normally, user settings override system settings unless you lock the system ones as mandatory. Before packaging anything, always check whether the application supports system-level configuration: if it only allows per-user settings, you will have to apply the adjustment to each profile.

Beyond those two, any company or public institution introduces a third level:

> * **Organization-level configuration**: These are the corporate settings you apply to an entire department or the whole organization (proxy, certificates, LibreOffice template, corporate wallpaper) and, when needed, lock down so the user cannot change them—much like Group Policy Objects (GPO) on Windows.

Defining these rules in a common package keeps every computer from becoming a snowflake and makes life much easier for the support team when handling a ticket. With migasfree, you maintain them in one place and deliver them automatically to every workstation that needs them.

An example of organizational configuration would be a package setting LibreOffice identity details according to a **defined corporate policy**, preventing users from modifying this information.

### Release Management

This is the second major challenge you will have to deal with.

On one hand, you must decouple from your GNU/Linux distribution’s public repositories, for the simple reason that you cannot allow your GNU/Linux distribution to control the changes installed on your machines instead of your organization.

Can you imagine what would have happened in AZLinux when openSUSE replaced OpenOffice with LibreOffice? When users turned on their computers at 8:00 AM, the upgrade to LibreOffice would start automatically, potentially causing many incidents. Would everything work? Is it not better to test LibreOffice in your organization before deploying it to all your machines?

Having the ability to roll back a change deemed undesirable is important.

You must decide for yourself what software your users should have and, therefore, you must configure package managers against your own package repositories and manage them somehow.

Additionally, it is advisable to be able to schedule who receives these changes and when.

Imagine again the example of replacing OpenOffice with LibreOffice. We would be talking about an upgrade of nearly 500 MB per computer, which, multiplied by all machines across an organization, could generate substantial network traffic.

An advantage of planned releases is that it allows distributing changes gradually, so that if bugs arise, only a few machines are initially affected, giving you more breathing room to resolve any incident.

For all these reasons, and because standard distribution repositories lack release scheduling mechanisms, we decided to develop migasfree, extending the concept of a package repository into a deployment: a dynamic, schedulable package repository.

### migasfree Deployment

A migasfree deployment is simply a standard repository combined with the ability to centrally specify who accesses that repository and when.

Let us see how migasfree behaves regarding repositories:

> 1. The changes to be released are packaged and uploaded to a migasfree server.
> 2. A deployment is created with the uploaded packages, specifying to whom (user + computer attributes) and when those changes should be applied.
> 3. The migasfree server creates a physical repository (identical to that of any GNU/Linux distribution) containing those packages, using standard repository creation tools (createrepo for RPM packaging or apt-ftparchive for Debian packaging).
> 4. When a migasfree client connects to the server, it sends its attributes.
> 5. The server queries deployments to determine, based on those sent attributes, the list of physical repositories available to the client, and returns them.
> 6. The migasfree client configures the list of physical repositories received from the server in the Package Manager.
> 7. Next, the migasfree client instructs the Package Manager to remove, install, and update packages from the physical repositories.

### Organic Scalability: The Attribute as DNA

In migasfree, an attribute is not just a piece of inventory data: it is the condition that decides which software and configuration each computer receives. That way you stop sorting machines by hand into fixed lists or folders, because each computer reports its real situation (network or VLAN, department, hardware model, user) and the server acts accordingly:

- **Relocation without manual work**: If you move a computer from one building or VLAN to another, on the next synchronization its attributes change and migasfree adjusts its printers, proxy, or applications without you lifting a finger.
- **Automatic adaptation to hardware changes**: If you swap out a graphics card or plug in a different peripheral, the computer reports the new component, removes the old driver, and installs the matching one.
- **Rules instead of endless lists**: You define rules like “for the entire Accounting network, install this package.” Tomorrow you add fifty new computers to that network and they get everything on their own, without adding them one by one.

### CCS in Your Organization

In the previous chapter, we saw the CCS process across open-source projects as well as GNU/Linux distributions.

This process should also be adopted in your organization, as illustrated in: *Closed-Loop Governance with migasfree*.

1. A user submits a change **request**.
2. A developer implements the requested software configuration **change** inside a **package**, building it and storing it on a migasfree server. To do this, they typically use **CI to automate** and simplify package **building** and **storage** tasks.
3. The **release** is performed by creating a **migasfree deployment** specifying which computers should receive the change and, if needed, a rollout schedule (using schedules). **CD can be used to automate** the **release** via the migasfree server API.

   Going live—or **deploying the change**—takes place automatically when the migasfree client performs its synchronization.

4. **Verification and tracking** close the loop. Publishing the package is not the end of the job: you need to see in the migasfree console how many computers installed it properly, which ones returned an error, and which ones are still on the previous version (with no *drift*). That way you know for sure what is actually installed across the fleet instead of relying solely on what the ticket says.

>

In AZLinux, we can distinguish between these two types of change requests:

- **Application updates**. If we receive a request to update Mozilla Firefox, for example, we download the desired version from the distribution repositories. We test it in the lab, recording any relevant information in the change request. Finally, if everything is sound, packages are released through a migasfree deployment, scheduling their distribution (see A in: *Software Configuration Management Processes*).
- **Application customization**. This occurs when a change request arrives to add a synonym search engine to Mozilla Firefox, for instance. We then add the code to install that search engine into our own AZLinux package (azl-firefox) and release it in a migasfree deployment, scheduling its distribution (see B in: *Change Control System Processes*).

The image *AZLinux 22 Package Structure* illustrates how packages developed in AZLinux are organized. Although extensive at first glance, this structure is the result of years of gradual evolution: in 2008 we started with a single package in AZLinux 1, and since then we have expanded and reorganized it to improve decoupling and optimize dependencies among our packages.

#### CI/CD

In Chapter 2 (Software Management) we saw the full DevOps loop and the difference between **Continuous Delivery** and **Continuous Deployment**; here we focus on implementing CI/CD in migasfree by automating three steps: a clean **build** in an isolated environment, **uploading** the package (`migasfree-upload`), and **deploying** it to the target projects. When you maintain multiple distributions and dozens of packages, a pipeline prevents manual mistakes and ensures traceability for every release.

> #### NOTE
> On AZLinux desktops we apply **Continuous Delivery**: the pipeline builds and uploads the package to the repository, while we create the migasfree deployment manually due to the wide variety of edge cases across the desktop fleet.
> For servers, by contrast, we apply **Continuous Deployment**: we keep one migasfree deployment per package and project that CI/CD itself updates automatically through the migasfree API.

In AZLinux, every package is maintained centrally through a [GitLab](https://github.com/gitlabhq/gitlabhq) project. Each of these projects contains the `.gitlab-ci.yml` file where we **automate** change activities.

A single GitLab project typically serves multiple migasfree projects (such as `AZL-22`, `AZL-24`…) by defining a two-stage workflow in `.gitlab-ci.yml` triggered only when tagging a new release:

- **`build`**: compiles the package inside a clean Docker container based on the target distribution (with `debuild` and packaging dependencies) and exports the `.deb` files as temporary artifacts.
- **`upload`**: takes those artifacts and uploads them to the corresponding project on the migasfree server via `migasfree upload` (for example, setting `MIGASFREE_PACKAGER_PROJECT`).

  > **NOTE:** In GitLab’s Settings > CI/CD > Variables, the variables MIGASFREE_CLIENT_SERVER, MIGASFREE_PACKAGER_USER, and MIGASFREE_PACKAGER_PASSWORD must be configured at the group or project level. You have the complete `.gitlab-ci.yml` and `Dockerfile` recipe updated for migasfree v5 in the Recipes.

In summary, with CI/CD properly configured, the developer handling the change can focus solely on modifying package files and tagging them with a new version. The rest of the process runs completely automatically.

#### Tools

While in Chapter 2 (Software Management) we categorized SCM tools according to their conceptual families (VCS, CI/CD, project managers, and configuration management), in AZLinux practice we assemble these components into a cohesive operational *stack* spanning the entire governance cycle:

##### SCM Operational Stack in AZLinux

| CCS Activity   | Tools                                                                                                                | Category                                                      | Role in Workflow                                                                       |
|----------------|----------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|----------------------------------------------------------------------------------------|
| **Request**    | [Redmine](http://www.redmine.org/)                                                                                   | Project manager                                               | Issue tracking, change prioritization, and formal traceability.                        |
| **Change**     | [VSCodium](https://vscodium.com/), [GitLab](https://github.com/gitlabhq/gitlabhq), [Docker](https://www.docker.com/) | IDE, VCS, and containers                                      | Package code editing, version control, and clean compilation in isolated environments. |
| **Release**    | [migasfree](http://migasfree.org)                                                                                    | Systems management system                                     | Attribute-based distribution, dynamic repositories, and deployment schedules.          |
| **Audit**      | [migasfree](http://migasfree.org), [Redmine](http://www.redmine.org/)                                                | Telemetry and projects | Verification of software convergence and formal sign-off on change requests.           |
> #### NOTE
> migasfree centrally provides real-time visibility into the state not only of the server, but also of every registered computer. This makes it an ideal platform for auditing both hardware inventory and convergence towards the software state prescribed by the organization.

### Technical Specialization

When we rolled out SCM at the Zaragoza City Council’s User Support Center (CAU), the team naturally organized itself around what each person did best.

On one side, the people preparing changes ended up mastering the operating system, packaging, and clean testing. On the other, the rest of the team focused on talking with users, diagnosing incidents, and writing clear change requests. We didn’t design it on an org chart: it happened organically once we saw that splitting roles cut down errors and sped up response times.

In day-to-day operations, bringing SCM to the desktop with migasfree gave us exactly what we wanted: knowing who changed what, rolling back without panic, avoiding configuration clashes, and fixing production outages with far less stress.

### Summary (Centralized Management)

Packaging configurations in layers, classifying computers by attributes, and closing every change request by checking the result in the console turns daily administration into repeatable, surprise-free work—whether you work solo or on a team.

In Chapter 4 (Features) you will see where migasfree came from, how it evolved into version 5, and when it is the right tool—and when it is not.

## Features

> Things aren’t said, they’re done—because in doing them, they speak for themselves.
> — Woody Allen.

To understand migasfree, it helps to know what real problem it was born to solve and how far it has evolved. In this chapter we walk through its origin in AZLinux, the architectural leap to version 5, its current capabilities, the open-source pillars it builds on, and an honest guide to decide when it fits your fleet and when another tool is a better match.

### The birth of migasfree

In 2005, all political groups in the Zaragoza City Council unanimously agreed, in a municipal government plenary session, to support policies for the use of Free Software, and specifically, to promote Free Software programs in the municipal employee’s desktop environment. The Directorate-General for Science and Technology assumed, initiated, and promoted this important challenge.

-  Eduardo Romero Moreno, [Free Software Desktop Migration](http://www.zaragoza.es/contenidos/azlinux/migracionescritoriosl.pdf), 2011

This project was planned in three phases:

- **First phase**: Migrate to applications that had a low impact on users and technicians in the current Operating System (at that time, Microsoft Windows XP).
- **Second phase**: Replace the Microsoft Office 97 suite with the free software suite OpenOffice.
- **Third phase**: Replace the Windows XP OS with a Linux-based operating system. This phase began in 2008.

To start the third phase, the first prototypes of what would become the first version of **AZLinux**  had to be built. In these prototypes, customization was performed manually on a machine whose hard drive image served to clone it onto other machines and perform the relevant tests.

-  Pronounced “ah-theta-linux” (from Spanish *Ayuntamiento de Zaragoza Linux*, Zaragoza City Council Linux).

At that time, we learned to package and began introducing our customizations into our own packages. The advantage over manual customization was very significant.

With the first real migrations, the need to update our packages arose. After testing *Zenworks for Linux* without success, we decided to create our own package repositories. We wanted to emulate what we were already doing with XP desktops. That is, distributing software based on the Organizational Unit to which a user belonged in our LDAP. With a bit of *Bash scripting*, in May 2009, we implemented what would be dynamic repositories configured on the client depending on the context.

This was undoubtedly a great idea, but the management of these dynamic repositories was manual and very error-prone.

Managing these dynamic repositories fell to me, so I decided to simplify the process and immediately build the first *migasfree prototype*. In just two weeks of coding, during my off-work hours, I developed a basic prototype, showed it to my colleagues, and put it into production in June 2009.

> #### NOTE
> Today, 80% of the roughly 5,000 desktops used by municipal employees at Zaragoza City Council run GNU/Linux. Mission accomplished!

### Versions

The first prototype was only compatible with RPM packaging and the YUM package manager, and the bash code executed on the client was generated on the server.

After using migasfree in production for a while, we realized it could be a useful system for other organizations. My colleagues gave me the necessary push to make the code public. Thus, during the summer of 2009, I organized the menus, optimized the code, and adapted migasfree to be compatible with different operating system versions and package managers. The project was [published](https://github.com/migasfree/migasfree) on [GitHub](https://github.com/) in April 2010 and named “migasfree with fried eggs”, because according to my colleagues, the logo looked like a fried egg. What do they know about art?

In November 2011, José Antonio Chavarría, developer of AZLinux, rewrote and published the [migasfree client](https://github.com/migasfree/migasfree-client). He also made major changes to the server structure, which led us to define an API to establish communication between the client and the server. To strengthen system security, we introduced the use of asymmetric keys. This new version was nicknamed “migasfree no trans”, alluding to cleaner, more refined code—something I take with humor and as a way of acknowledging my own limitations.

Little by little, we added new features to the system, and by early 2013, José Antonio Chavarría redesigned the navigation and look of the server. This new version was called “migasfree with chocolate”.

In February 2014, we released version 4 of the server (*migasfree grape edition*). This version uses [bootstrap](http://getbootstrap.com/) to provide the application with a web design adaptable to different devices. In addition, it incorporates various improvements of all kinds.

In 2015, we joined a disruptive wave: [docker](https://es.wikipedia.org/wiki/Docker_(software)). This freed us from having to fight with dependencies of the components we used on the server and from having to publish the packages we generated for different GNU/Linux distributions (we used component versions that had not yet been released, which created real headaches).

With *docker*, we managed to place the server and its dependencies in a virtual container (a Debian one) that could run on any GNU/Linux server. This gave us the flexibility and portability to run the server very easily, both on physical hardware and in the cloud.

Version 4 has been active for the longest time, but while it was running, José Antonio Chavarría and I were imagining and working on what would become [suite version 5](https://migasfree.org/blog/2015/2015-04-10-nullius-in-verba.html).

For version 5, José Antonio focused on separating the migasfree administration console from the backend services, expanding and improving the REST API, which was functional in v4 but merely experimental. He made a first attempt at an [administration console](https://www.youtube.com/watch?v=3C4axcxuLXg) with Nuxt, but soon discovered Quasar, a framework for Vue, so he started over once he saw how much work it would save. With what he learned, it was [migasfree-play](https://youtu.be/uon6ScXdbPM)’s turn, also built with Vue and Quasar. He also rewrote the [client](https://www.youtube.com/watch?v=v35cWLoEKII), breaking server API calls down into atomic operations, which makes it easy to develop specialized clients for specific tasks in the future.

On the server side, the change has been just as deep. Besides improving the database (where packages are now first-class entities), we separated functions that previously all lived together. Compared to v4’s two containers (`database` and `server`), v5 splits the workload into specialized containers by role: web ingress and certificates, database and cache, repository publishing for each operating system (APT, RPM, Pacman, APK, or Windows), background tasks, and optional extras such as remote support or the AI assistant. That way you can upgrade or scale only the piece you need without touching the rest—in Chapter 10, we will walk through each service in detail.

While José Antonio dedicated himself to coding, I focused on configuring and optimizing all these containers using Swarm. Our goal was for an administrator, even with basic knowledge of Docker and Swarm, to be able to deploy and maintain a migasfree server easily. Furthermore, we sought to ensure easy scalability, leveraging Swarm to deploy multiple instances of components across different nodes in the cluster.

During this period, another technological hurricane hit us all: **generative artificial intelligence**.

At first we tried building our own AI assistant for migasfree, but we quickly dropped the idea when we discovered **MCP** (*Model Context Protocol*), an open standard that connects any modern AI assistant to your tools. That is how our MCP server was born: it lets an assistant query the real-time state of your computers, the API, and the documentation in read-only mode. In practice, you can ask it in plain language things like  *“which computers have gone more than a week without syncing?”* or  *“which machines failed on the latest Firefox package?”* without writing SQL queries by hand.

This integration completely changed our pace of work: it let us thoroughly polish the existing codebase and build new projects such as **migasfree-agent**, which would have been out of reach for such a small team without AI assistance.

After this intense cycle of innovation and redesign, the first beta versions of **migasfree 5.0** saw the light of day in 2025, consolidating with the release of stable versions throughout 2026.

I look back and catch myself smiling as I remember that old white laptop where I wrote the first prototype of migasfree. Seeing how far the project has come by version 5, I cannot help feeling moved by how far we have traveled. Yet beyond lines of code and new features, this journey has been one long continuous lesson for me—and realizing that makes me smile.

> **NOTE:** If your organization comes from a legacy migasfree v4 installation, in Chapter 21 you will find a comparative summary of what is new in v5 and the automated procedure using `migasfree-swarm` (`migration/` directory) to convert your database and package store.

### Software used

> We are like dwarfs standing on the shoulders of giants, so that we can see more than they, and see further, not because our vision is sharper or our stature greater, but because we can raise ourselves higher thanks to their giant stature.
> — Bernard of Chartres.

Listing every last library migasfree relies on would be endless, but its core free-software pillars are worth knowing. At the application and web layer it builds on [Python](http://www.python.org/), [Bash](https://tiswww.case.edu/php/chet/bash/bashtop.html), and [JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript), alongside [Django](https://www.djangoproject.com/) for the business core, [Uvicorn](https://uvicorn.dev/) at the ASGI layer, and [Vue](https://vuejs.org/) / [Quasar](https://quasar.dev/) for the administration console and `migasfree-play`.

For infrastructure, persistence, and load distribution, the *stack* combines [Docker](https://www.docker.com/) and [Swarm](https://docs.docker.com/engine/swarm/), [HAProxy](https://www.haproxy.com/) as reverse proxy, [Nginx](https://nginx.org/) to serve repositories, [Celery](https://docs.celeryq.dev/en/stable/) for asynchronous queues, [PostgreSQL](http://www.postgresql.org/) as relational database, and [Redis](https://redis.io/) in memory, all running on [Debian](https://www.debian.org) and [Alpine Linux](https://alpinelinux.org/) (for lightweight images and MCS). In Chapter 10 (Stack), you will see how each of these pieces fits together.

> #### NOTE
> One of the advantages of working with free software is the ease with which you can create projects, as you can mix different components without worrying too much about licensing issues. A wonderful example of this was adding hardware inventory capture on client machines thanks to the [lshw](http://ezix.org/project/wiki/HardwareLiSter) command. With a few lines of code, I integrated it with the migasfree database from the very first versions.

### When to Choose migasfree (and When Not To)

No single systems-engineering tool fits every job. Knowing honestly where migasfree excels—and in which scenarios another family of tools is the better pick—will save you months of architectural friction and mismatched expectations.

The following comparison positions migasfree alongside the three tool families it is most often compared with (or mistaken for) inside an IT department:

| Family                                                                                             | Where It Fits Best                                                                                                                          | Fit Relative to migasfree                                                                                                                                                                                                                                                                                                                                                                                       | Coexist?                                                                                                                                                                                                                                  |
|----------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Configuration managers** (*Ansible, Puppet, Salt*)                                               | Server orchestration, cloud infrastructure, clusters, and provisioning over SSH or an agent.                                                | Migasfree specializes in user workstations and intermittently connected fleets: pull-based convergence at boot, dynamically signed repositories, the `migasfree-play` catalog, printers, MGI/MCS cloning, and TDA.                                                                                                                                                              | **Yes**: Ansible can deploy `migasfree-client` on machines already in production (brownfield, Chapter 21) or run inside packages. |
| **Corporate MDMs** (*Intune, Jamf, FleetDM*)                                                       | Mobile fleets (iOS, Android), zero-touch Apple provisioning (macOS/DEP, FileVault), and Entra ID compliance.                                | Migasfree v5 delivers mature GNU/Linux support and structured Windows management via `WPT` (Chapter 17), **but it is not an MDM and has no native macOS or mobile support**: although the database records `Darwin`, there is no macOS PMS service or Apple MDM protocol support.                                                                                               | **Yes**: migasfree governs the Linux and hybrid estate while Jamf, FleetDM, or Intune handle macOS and mobile devices.                                                                                                                    |
| **Package-based fleet and repository managers** (*Foreman/Katello, Uyuni, Ubuntu Landscape, WAPT*) | Corporate repository lifecycle management and mass patching on RHEL/SUSE/Ubuntu servers, or cross-platform package-based deployment (WAPT). | These are the closest competitors in philosophy. Compared to heavy data-center platforms (Foreman/Uyuni) or single-vendor tools (Landscape), migasfree is lighter for desktops and adds attribute/formula-driven dynamic repositories, printers, MGI/MCS, `migasfree-play`, and TDA; compared to WAPT, it prioritizes native Linux PMS without per-module commercial licensing. | **Rarely**: they cover the same operational ground (unless you use Foreman/Uyuni for servers and migasfree for desktops).                                                                                                                 |
| **Immutable systems** (`rpm-ostree`, `bootc`, NixOS)                                               | Updates where the entire system image is replaced at once and you can roll back immediately at boot.                                        | migasfree builds on classic package managers (APT, DNF, Pacman, APK, WPT) and file diversions using `dpkg-divert` or `.d` directories (Chapter 8). Forcing traditional repositories onto a read-only system goes against its design.                                                                                                                                                  | **Partial**: MGI generates base images for classic distros; `bootc` or NixOS fleets use their own image builders.                                                                                                                         |

#### Five Clear Signs of When NOT to Choose migasfree

If you recognize yourself in any of these five scenarios, you are better off picking another tool outright or limiting migasfree to the rest of your fleet:

1. **Predominantly macOS or mobile fleet (iOS / Android)**: choose a dedicated MDM such as Jamf, FleetDM, or Intune. Managing Apple devices without native MDM APIs (MDM profiles, FileVault escrow, remote wipe) leaves you blind on compliance and corporate encryption.
2. **100% Windows shop already licensed for Microsoft 365 + Entra ID + Intune**: if your organization already pays for Intune and depends on Conditional Access, Autopilot, and native MDM policies, leveraging that built-in stack is usually more direct than adding `WPT`; conversely, migasfree shines most in GNU/Linux estates and open-sovereignty hybrid Linux + Windows environments.
3. **Disposable cloud servers or ephemeral containers**: if your virtual machines or containers are spun up and destroyed automatically every few minutes (for example, with Kubernetes or Terraform), it makes no sense to manage them with migasfree, which is designed for long-lived machines that evolve over time. By contrast, migasfree fits well on stable servers (bare metal, classic VMs, or the container hosts themselves).
4. **Workstations based on read-only (immutable) operating systems** (`bootc`, `rpm-ostree`, NixOS): on these systems you do not install individual packages with `apt` or `dnf`; instead, the entire operating system image is replaced at once. Because migasfree relies on traditional package managers, it adds no value in that kind of fleet.
5. **Very small teams with no capacity to package changes**: migasfree requires SCM discipline (packaging and versioning configurations instead of firing ad-hoc SSH commands). For 15 or 20 machines with nobody maintaining packages, a handful of Ansible playbooks is lighter.

> **NOTE:** **Architect’s note: where migasfree truly shines**

Migasfree’s sweet spot is medium and large fleets (from a few dozen to tens of thousands of machines) running **GNU/Linux or hybrid Linux + Windows** that seek open-source technological sovereignty, tolerance for intermittent connectivity, attribute-driven convergence, unprivileged self-service (`migasfree-play`), integrated MGI/MCS cloning, and zero per-seat licensing costs.

### Summary (Features)

You now know where migasfree comes from, which open-source building blocks power version 5, where it shines—GNU/Linux or hybrid Linux + Windows fleets with intermittent connectivity—and when another tool is a better fit (Apple MDMs or immutable operating systems).

That wraps up **Part I**. In Part II (Getting Started) we move to hands-on practice: you will set up your lab, clone a computer from scratch, and package your first configuration.

## II. Getting Started

Changing the way you administer your computers is never comfortable at first: it means letting go of ingrained habits (one-off scripts, manual clones, quick fixes over SSH) and trusting a different method. The best way to lose your hesitation is to see it work with your own eyes.

In this second part of *fun with migasfree*, you will set up a server and a client in a **test lab** so you can experiment right away without risking anything in production.

Please note that the configurations and simplifications we make in this section are designed exclusively for this testing and learning environment. In a real environment, infrastructure deployment requires the use of valid DNS domain names (FQDN) and corporate certificates (which we will cover in Part III), as well as rigorous planning for high availability, sizing, and business continuity (which we will see in Part IV).

If in the first part of this book we saw the theory, now it is time to put it into practice and explore the comprehensive process of Software Configuration Management (SCM).

You will learn how to:

- **Chapter 5 (First contact)**: deploy your complete lab with the server in Docker Swarm and your first client workstation.
- **Chapter 6 (Provisioning)**: build a Golden Image (MGI) and clone machines from scratch with MCS.
- **Chapter 7 (Packaging)**: create your own packages and distribute software in a controlled, auditable way following SCM best practices.
- **Chapter 8 (Evolution)**: customize and protect corporate configurations using diversions (`dpkg-divert`) and consolidate the evolution of the base image.

Let’s get to it!

## First Contact

> Unity is variety, and variety in unity is the supreme law of the universe.
> — Isaac Newton.

In this chapter, I will guide you step by step through setting up a **hands-on lab** with a migasfree server and client. The goal of this first contact is to introduce the core concepts in an accessible way, saving the more complex technical details for later chapters.

In this exercise, you will install the migasfree client on an existing operating system. This approach makes it easier to understand the internal workings of the system and teaches how to integrate existing organization computers. To address bare-metal deployments or mass provisioning, migasfree provides MCS (*migasfree Clone System*) and MGI (*migasfree Golden Image*), tools we will cover in Chapter 6 (Provisioning) to fully automate onboarding new computers.

### Preparation

This lab consists of two virtual machines running on [VirtualBox](https://www.virtualbox.org/): on the first one we will install a migasfree server, and on the second one we will install the migasfree client.

If you have physical computers available, you can also set up the lab that way. However, the instructions I will give you here are based on using VirtualBox.

To build the lab for this book, **VirtualBox 7.2.14** was used. Install this version or higher on a physical host computer with at least 16 GB of RAM and 4 CPUs. Naturally, if you have more resources available, the experience will be even smoother.

To ensure your user has the right permissions to manage virtual machines and access storage devices, add your user to the `vboxusers` and `disk` groups once VirtualBox is installed:

```bash
sudo usermod -aG vboxusers,disk $USER
```

> **NOTE:** Remember that you must log out and log back in (or reboot the system) for the new group memberships to take effect.

#### FQDN

It is essential to choose a suitable FQDN (Fully Qualified Domain Name) for the server and other domains up front. For this lab, we will use **migasfree.acme.com** as the FQDN.

Main Name:

> * **migasfree.acme.com**

Other domains that will be used:

> * **portainer-migasfree.acme.com**
> * **datastore-migasfree.acme.com**
> * **database-migasfree.acme.com**
> * **datashare-migasfree.acme.com**
> * **worker-migasfree.acme.com**
> **NOTE:** To keep this lab setup simple and avoid extra infrastructure, we will resolve these FQDNs by adding the corresponding entries to the `/etc/hosts` file on the machines involved. In a production environment, these names must be registered on a DNS server (corporate/internal if on a private network, or via public **A**/**CNAME** DNS records if the server is deployed on the Internet).

#### Manager virtual machine

We will install the migasfree server on [Debian Trixie](https://www.debian.org/); download its [debian-13.x-amd64-netinst.iso ISO image](https://cdimage.debian.org/debian-cd/current/amd64/iso-cd/).

Create a new virtual machine in VirtualBox named `manager`.

> * Name: **manager** (will act as the Docker Swarm *manager* node, the container orchestrator covered in detail in Chapter 9 (Infrastructure))
> * ISO Image: **Select the Debian Trixie ISO image you just downloaded**
> * Domain name: **acme.com**
> * Install Guest Additions: **Yes**
> * RAM Memory: **8192 MB** (minimum)
> * Processors: **2 CPUs** (minimum).
> * Disk size: **60GB** (minimum)

Click **Finish** to start the unattended Debian installation (this process will take a few minutes, so it is a good time to grab a coffee).

Once the installation completes, enable bidirectional shared *clipboard* between the host machine and the VM.

Shut down the manager virtual machine.

Increase the video memory of the manager virtual machine for a better graphical experience by opening **Settings > Display**:

To optimize network performance, switch the adapter to a more efficient one under **Settings > Network**:

- Adapter Type: **Paravirtualized Network (virtio-net)**

Using the *virtio-net* driver replaces traditional hardware emulation with a much lighter, more efficient paravirtualization protocol, preventing potential network stalls after long periods of operation.

Now clone the manager virtual machine to create another VM named VM-001.

> * Name: **VM-001**

Click **Finish**.

##### Configuring the Manager virtual machine

In the settings of the manager virtual machine, change the network adapter to **Bridged Adapter** and select your active network interface (Ethernet or Wi-Fi).

Start the `manager` virtual machine.

Once the virtual machine has booted and you have logged in as user `vboxuser`, we will configure its static IP address and disable the `NetworkManager` service.

Open a terminal and log in as the privileged user (*root*):

```bash
sudo su
```

To prevent `NetworkManager` from interfering with static network management, disable it if present:

```bash
systemctl stop NetworkManager
systemctl disable NetworkManager
```

Edit the `/etc/network/interfaces` file:

```bash
nano /etc/network/interfaces
```

Add the static configuration to the end of the file, replacing values according to your local subnet:

```text
auto enp0s3
iface enp0s3 inet static
    address 192.168.1.220
    netmask 255.255.255.0
    gateway 192.168.1.1
```

In our lab, the static IP address we will use is `192.168.1.220` and the gateway is `192.168.1.1`, though you can adjust these values to match your own network.

Configure the DNS server in `/etc/resolv.conf`:

```bash
echo "nameserver 8.8.8.8" > /etc/resolv.conf
```

Next, add the migasfree server resolution lines to the `/etc/hosts` file:

```bash
cat <<EOF >> /etc/hosts
192.168.1.220 migasfree.acme.com
192.168.1.220 portainer-migasfree.acme.com
192.168.1.220 datastore-migasfree.acme.com
192.168.1.220 database-migasfree.acme.com
192.168.1.220 datashare-migasfree.acme.com
192.168.1.220 worker-migasfree.acme.com
EOF
```

Flush the IP address previously assigned via DHCP and restart the networking service:

```bash
ip addr flush dev enp0s3
systemctl restart networking
```

Verify that the FQDN resolves correctly by testing network connectivity:

```bash
ping migasfree.acme.com
```

```text
PING migasfree.acme.com (192.168.1.220) 56(84) bytes of data.
64 bytes from migasfree.acme.com (192.168.1.220): icmp_seq=1 ttl=64 time=0.611 ms
```

##### Docker Installation

To install Docker, run the following commands adapted from the [official Docker documentation](https://docs.docker.com/engine/install/debian/#install-using-the-repository):

```bash
apt-get update
apt-get install -y ca-certificates curl
install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/debian/gpg -o /etc/apt/keyrings/docker.asc
chmod a+r /etc/apt/keyrings/docker.asc
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/debian \
  $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | \
  tee /etc/apt/sources.list.d/docker.list > /dev/null
apt-get update
apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

Verify that Docker is installed:

```bash
docker version
```

##### migasfree-swarm

Now we will install the migasfree cluster. To do this, we will retrieve the latest version of migasfree-swarm:

```bash
wget -O - http://migasfree.org/pub/install-swarm | bash
```

> **NOTE:** This script automatically downloads the latest released version of the deployment tool and configures it in your environment.

Initialize the configuration:

```bash
migasfree-swarm config
```

Set `DATASHARE_FS` to **local** (shared storage inside the node itself for the lab; in multi-node production, **nfs** is used):

```text
DATASHARE_FS (local | nfs): local
```

Download the Docker images.

```bash
migasfree-swarm pull
```

Deploy the server:

```bash
migasfree-swarm deploy
```

Now enter a name for the STACK and the FQDN:

```text
STACK(): test
FQDN: migasfree.acme.com

Warning! This system is not a Swarm node.
Do you want to create a manager node? (Y/n): Y
```

> **NOTE:** The **STACK** is the service stack identifier in Docker Swarm. If you run a single instance, you can use `migasfree` as the default name.

Wait for the base services to initialize. When “migasfree we are ready” appears, you can access the web console:

> **NOTE:** Because a self-signed certificate was generated, a security warning will appear in your browser. Accept the certificate to proceed.

Wait for the remaining services to start (everything should show up in green):

#### A First Look at the Server

To log in to the web console, first retrieve the administrative credentials:

```bash
migasfree-swarm secret
```

You will get output similar to the following:

```text
root@migasfree-server:/home/vboxuser# migasfree-swarm secret

● portainer:

    LxtaOymswAqu GcdryHnjrCitEUZgMgpDd0S3yVY1FU

● Stack test:

    ● database_console:

        HMnjPZIBUA9p@migasfree.acme.com X2RO7fA6qumPJCSyLfeSKgBjwlmKRroL

    ● Others:

        HMnjPZIBUA9p X2RO7fA6qumPJCSyLfeSKgBjwlmKRroL
```

Notice that three pairs of credentials (username and password) are displayed:

- **portainer**: for Docker container management access.
- **database_console**: for connecting to the database console.
- **Others**: for authenticating to the migasfree web console and all remaining services.

> **NOTE:** These credentials constitute the root or *bootstrap* account generated during initial cluster deployment. Store them securely.

Click on the migasfree console icon.

Log in by entering the credentials from the **Others** section.

As expected, there are no registered computers yet.

At this point, we will shut down the `manager` virtual machine to take a snapshot in VirtualBox, allowing us to restore this clean initial state at any time.

```bash
systemctl poweroff
```

> **NOTE:** Always perform a clean shutdown of the virtual machine (by running `systemctl poweroff` as root or using VirtualBox’s ACPI shutdown option) before taking a snapshot.

Finally, boot the `manager` virtual machine and verify that the services are active:

Congratulations! Your migasfree server is now fully operational. We made it quick and easy, didn’t we?

#### Configuring the VM-001 virtual machine

Now boot the `VM-001` machine and open its terminal. Because you cloned it before switching `manager` to bridged mode, `VM-001` stays on a **NAT** network and can reach the server bridged IP without changes.

##### Network and Identity Configuration

Access the terminal as user `root`:

```bash
sudo su
```

Set the hostname and update `/etc/hosts`:

```bash
hostnamectl set-hostname VM-001.acme.com
sed -i 's/127.0.1.1.*/127.0.1.1       VM-001.acme.com VM-001/' /etc/hosts
```

Next, add the migasfree server resolution lines to the `/etc/hosts` file:

```bash
cat <<EOF >> /etc/hosts
192.168.1.220 migasfree.acme.com
192.168.1.220 portainer-migasfree.acme.com
192.168.1.220 datastore-migasfree.acme.com
192.168.1.220 database-migasfree.acme.com
192.168.1.220 datashare-migasfree.acme.com
192.168.1.220 worker-migasfree.acme.com
EOF
```

Verify that domain names (FQDN) resolve correctly:

```bash
ping migasfree.acme.com
```

```text
PING migasfree.acme.com (192.168.1.220) 56(84) bytes of data.
64 bytes from migasfree.acme.com (192.168.1.220): icmp_seq=1 ttl=64 time=0.611 ms
```

##### Installing the Self-Signed CA Certificate

Add the CA certificate used to self-sign the server to the operating system’s trust store:

```bash
wget --no-check-certificate \
  -O /usr/local/share/ca-certificates/ca-migasfree.acme.com.crt \
  https://migasfree.acme.com/pool/install/ca-migasfree.acme.com.crt

/usr/sbin/update-ca-certificates --fresh --verbose
```

##### Installing migasfree-play, migasfree-client, and migasfree-agent

In the same terminal, as user `root`:

```bash
wget -O - http://migasfree.org/pub/install-client-v5-fwm | bash
```

This will install the packages `migasfree-play`, `migasfree-client`, and `migasfree-agent` on the client system.

Next, configure migasfree-client to tell it which server to connect to:

```bash
migasfree conf --server migasfree.acme.com
```

This command updates `/etc/migasfree.conf`, setting the server URL to `https://migasfree.local`.

```ini
[client]
Server = migasfree.acme.com
```

Although we just modified the client configuration with this command, remember the Golden Rule of systems management:

> #### NOTE
> All application and operating system configuration changes must be packaged and managed centrally through migasfree, avoiding manual changes to client files.

### Synchronization

Synchronization is the process by which the client contacts the server, sends its hardware and software inventory (attributes), and applies the assigned deployments.

Run the synchronization command as user `root`:

```bash
migasfree sync
```

You will see output similar to this (observe all the steps performed during synchronization):

```text
root@VM-001:/home/vboxuser# migasfree sync
migasfree version: 5.0

Config options: /etc/migasfree.conf
        Project: debian-gnu-linux-13 (DEFAULT)
        Server: https://migasfree.acme.com (FILE)
        Auto update packages: True (DEFAULT)
        Manage devices: True (DEFAULT)
        Upload hardware: True (DEFAULT)
        Proxy: None (DEFAULT)
        Package Proxy Cache: None (DEFAULT)
        Debug: False (DEFAULT)
        Computer name: VM-001 (DEFAULT)

Running options:
        migasfree server version: 5.0
        SSL certificate: /tmp/migasfree-client/cert.pem
        PMS: apt
        Architecture: amd64
        Graphic user: vboxuser

-> Connecting to migasfree server...
-> Getting properties...
-> Evaluating attributes...
-> Uploading attributes...
-> Getting fault definitions...
-> Executing faults...
-> Uploading faults...
-> Getting repositories key...
-> Getting repositories...
-> Creating repositories...
-> Getting repositories metadata...
-> Getting mandatory packages...
-> Uninstalling packages...
-> Installing mandatory packages...
-> Updating packages...
-> Uploading software...
-> Getting devices...
-> Getting traits...
-> Ending synchronization...
-> Completed operations
```

### Verification

Verify the data gathered by the server by accessing the migasfree web console at `https://migasfree.local`.

- Look at the alerts section (you can see 3 initial alerts as shown in the image):
- Navigate to the computers section by clicking the `Computer` icon and then `Computers`:
  > * Click on `CID-1` to inspect the full details of the registered computer.
  > * Check the date and time of the last synchronization.
  > * Review the *hardware* inventory by clicking on the `product` field.
  > **NOTE:** The **CID** identifier stands for *Computer IDentificator*, a unique numeric identifier assigned sequentially to each computer upon its first registration with the server.

Congratulations again! You have registered your first computer in migasfree.

### migasfree Agent

Earlier we installed the `migasfree-agent` package on VM-001. This service runs in the background, maintaining a permanent encrypted connection that the machine itself opens toward the server (over HTTPS, authenticated with certificates on both ends). Because the client initiates the outbound connection, you can manage it remotely even when it sits behind a firewall or a NAT network.

However, it is necessary to restart this service because it was started before configuring the server address in `/etc/migasfree.conf`:

```bash
systemctl restart migasfree-agent
```

From the computer’s detail page in the migasfree web console, you can perform immediate actions:

- **Immediate synchronization**: Force the computer to execute `migasfree-client` on demand.
- **Remote control**: Launch **SSH** (command-line console), **VNC** (graphical desktop sharing), or terminal sessions directly from your browser.

### migasfree Play

We also installed the `migasfree-play` package on the `VM-001` virtual machine.

This is a graphical software center designed for end users, allowing them to install, update, and remove organizational software with a single click, without requiring administrative privileges (*root*).

We can launch `migasfree-play` from the VM-001 applications menu or by executing `migasfree-play` in a terminal.

> **NOTE:** Do not worry if we have only touched upon these tools briefly. In upcoming chapters, we will explore each of them in depth.

### Deployment

To conclude this hands-on lab introduction, we will perform a first practical deployment exercise.

Imagine a common administrative scenario: you want to replace the nano editor with vim across all client computers in your organization.

Navigate to the **Deployments** section in the migasfree web console, click **New**, and fill in the fields:

- **Name**: replace nano with vim
- **Project**:  *(select the project corresponding to your client)*
- **Origin**: Internal
- **Packages to install**: vim
- **Packages to uninstall**: nano
- **Included attributes**: SET-ALL SYSTEMS

Save the deployment. Next, in the client machine’s terminal, force a synchronization:

```bash
migasfree sync
```

In the terminal output, you will observe the client downloading metadata from the new deployment, uninstalling nano, and installing vim automatically.

```text
-> Getting repositories metadata...

...

Get:8 https://migasfree.acme.com/public/debian-gnu-linux-13/repos sustituir-nano-por-vim
InRelease [2.059 B]

...

-> Software diff

{'installed': ['+vim-runtime_2:9.1.1230-2_all.deb', '+vim_2:9.1.1230-2_amd64.deb'],
'uninstalled': ['-nano_8.4-1+deb13u1_amd64.deb']}
```

By assigning the `SET-ALL SYSTEMS` attribute, this policy applies universally to all computers registered in the project.

In this first exercise, we limited ourselves to managing packages already available in Debian’s official repositories (which migasfree orchestrates). In subsequent chapters, you will learn how to package and deploy your own custom software and configurations.

If you wanted to modify this policy in the future (for instance, to add emacs as well), you would simply edit the deployment in the console:

- **Packages to install**: vim emacs
- **Packages to uninstall**:  *(blank)*

As machines across your network run their periodic synchronizations, they will converge automatically to the newly defined Desired State.

### Mission Accomplished

Congratulations! In this first practical session, you have deployed a full migasfree server in Docker Swarm, configured a client workstation, synchronized inventories, and executed your first software deployment policy.

In the next chapter, you will learn how to provision computers from bare metal using MCS (migasfree Clone System), the automated network deployment and cloning system.

## Mass Provisioning

> Uncontrolled variation is the enemy of quality.
> — W. Edwards Deming.

In the previous chapter we set up a hands-on lab by installing the migasfree server and client on an existing operating system. Although this approach is useful for integrating isolated machines already in production, it is not the ideal procedure for fleet-wide management. Installing over a pre-existing system can carry forward prior configurations, unnecessary software, and inconsistencies that are hard to audit. If you need to onboard computers that are already working in production (what is commonly called a brownfield environment) without having to wipe or clone them from scratch on day one, see the phased guide using Ansible, SSH, and GPO in Chapter 21.

The fundamental goal of the migasfree architecture is to bring and maintain the entire fleet of computers in a single controlled, auditable state. To achieve this total convergence, the ecosystem combines two complementary pillars:

- **Base system standardization (MGI + MCS)**: Ensures that the initial operating system installation starts from a clean, identical, and homogeneous base state through the publication and deployment of master image releases.
- **Continuous maintenance and evolution (migasfree)**: Centrally manages package installations, software updates, and configuration changes throughout the entire workstation lifecycle.

This combination guarantees the principle of **state convergence**: regardless of which MGI version a computer was cloned with, the migasfree server is responsible for updating it and aligning it with the desired fleet version. Thus, a computer deployed with **Release 1.0** that subsequently synchronizes with migasfree will reach the exact same final state as a computer cloned with **Release 1.1** after its corresponding synchronization:

If both paths converge to the same result, what is the advantage of periodically publishing new releases? Primarily, **operational efficiency and network savings**. A computer freshly cloned with **Release 1.1** already packages into the master image all updates and software accumulated up to that date. This drastically minimizes the volume of data to download and installation time during the first synchronization with migasfree, which is critical in mass deployments or branch offices with limited bandwidth.

When facing mass deployments from scratch, fleet renewals, or critical disaster recoveries, this dual approach ensures a solid preliminary foundation before handing over control to continuous migasfree management.

To address base system deployment, the ecosystem relies on two fundamental components:

- **MCS** (*migasfree Clone System*): The lightweight tool based on a bootable USB drive responsible for deploying these images onto target computers (via HTTP network *streaming* or directly from the USB drive itself).
- MGI (*migasfree Golden Image*): The infrastructure to define, customize, and build operating system Master Images from the web console.

> **NOTE:** **Methodological note for the laboratory:** In this chapter, we are in the initiation phase (*Part II*). Our immediate goal is to have a freshly installed, clean client machine on which to practice packaging in the next chapter. Therefore, we will use the preconfigured `fwm` template and the MCS tool as a guided, rapid provisioning mechanism (*black box*).

Do not worry if you have not yet mastered every inner gear of the process: the deep engineering, declarative recipe design, and advanced customization of MGI will be studied in Chapter 15 (Master Images), while the internal architecture of MCS will be addressed in Chapter 18 (MCS).

**Separation of duties (inspired by CI/CD):** MGI and MCS bring the **CI/CD** cycle introduced in Chapter 2 (Software Management) into provisioning. Instead of installing a PC by hand and taking an image with Clonezilla or FOG every time something changes, with **MGI** you define in a recipe which base system and packages you want, and the server builds the image automatically (**CI**). Then **MCS** handles deploying that image onto new computers over the network or USB (**CD**). That way, whoever administers the server keeps the images centralized, and the field technician only needs to boot from the USB drive and pick what to clone.

### MGI Generation

The process of creating a master image (*Golden Image*) is not performed through manual cloning on physical disks, but rather declaratively and centrally from the migasfree web interface (**Master Images** menu).

The MGI architecture in the web console is structured across four levels:

1. **Configurations**: Define the technical baseline of the operating system (distribution, architecture, partitions, and base scripts).
2. **Flavours**: Allow creating variants on top of the same configuration without having to duplicate base definitions.
3. **Releases**: Represent stable tagging and versioning of the image set.
4. **Builds**: The automated compilation and image-generation process (**CI**). When you trigger a build from the web console, the server compiles the clean image in an isolated container, generates the compressed files, and automatically updates the remote catalog (catalog.json) located in the server’s public directory (/pool/mgi/catalog.json).

> **NOTE:** Image availability for deployment is controlled via the **promoted** property. An image will not appear in the MCS deployment menu until it is marked as promoted, preventing the inadvertent deployment of versions still undergoing testing.

### MCS Deployment

Once the MGI image is published in the server catalog, **MCS** comes into play. It is a live environment distributed as a bootable ISO image that transforms any USB flash drive or network PXE boot into an unattended mass installation station.

#### Obtaining the Boot Media

The MCS ISO image file (`mcs-<version>.iso`) comes preconfigured in the public path of your migasfree server (`https://migasfree.acme.com/pool/mcs/`). Because it is preconfigured, it requires no manual network adjustments when booting in a corporate environment with DNS.

You will need a USB drive of at least 4 GB (32 GB or more is recommended if you want to store images locally); in **Step 2** of this chapter’s hands-on lab you will see the specific options to write the ISO on Windows or GNU/Linux.

> **NOTE:** On the first boot from the USB drive, MCS will automatically expand its storage partition to use the entire remaining capacity of the drive, creating space to store local MGI images and logs.

#### User Interface Operations (TUI)

When booting the target machine from the boot media (selecting UEFI or Legacy boot according to the system), MCS presents a text-based interface (TUI) with the following main operations:

- **Network Clone**: Streams the MGI image directly from the migasfree server over HTTP or NFS, without saving the image locally. Ideal for environments with gigabit networks.
- **Local Clone**: Clones an MGI image previously stored on the USB drive itself, allowing installations in places without network connectivity or with limited bandwidth.
- **User Data Preservation (Preserve HOME)**: When selecting a project to clone, MCS analyzes the target disk partition layout. If it detects a compatible scheme, it offers the option to **preserve the `/home` partition**, upgrading the operating system while keeping existing personal files and user accounts intact.

  > **NOTE:** For security reasons, MCS verifies that the user with UID `1000` corresponds to the same username on both the old and new installations before preserving /home.

- **Local Images**: Allows listing, downloading, updating, or deleting MGI images stored on the USB drive.
- **Settings**: Allows customizing the URL or IP address of the migasfree server, the active project, and proxy parameters if necessary.

### The Complete Lifecycle

The integrated mass provisioning workflow is summarized in three synchronized phases:

1. **CI Phase (Web Console Build)**: The MGI is defined and built from the web console. Packages are downloaded, partitions are configured, and the .mgi image is compiled.
2. **CD Phase (Technician Operation with MCS)**: The technician boots the target computer from the USB drive, selects the image, and deploys it in minutes.
3. **Handover to migasfree**: Upon finishing image deployment, the computer boots into the new operating system, automatically runs `migasfree-client`, self-registers with the server, sends its hardware inventory, and applies assigned post-deployment policies.

### Hands-on Practice

To consolidate the concepts covered in this chapter, we will perform a complete hands-on exercise: from importing a preconfigured template to cloning a virtual machine using MCS.

The fwm template provides a base definition on Debian 13, designed specifically for the book’s exercises. It includes:

- **Partition layout** (`partition.yml`) optimized for desktop workstations.
- **Default flavour** (`workstation` in `flavours.yml`), configured with a lightweight graphical environment (LXDE).
- **Deployments and applications** (`deployments.yml` and `applications.yml`) ready to be tested.

Official migasfree templates are hosted in the public [project-templates](https://github.com/migasfree/project-templates) repository on GitHub. This repository gathers packaged and preconfigured projects for various distributions, allowing full projects to be easily imported directly from the web console.

#### Step 1: Import the fwm Template and Build the MGI

1. Import the fwm template into the migasfree console.

   Navigate to the **Configuration > Projects** menu in the migasfree web console and click **Import**:

   - **Catalog Origin**: Remote
   - **Template**: fwm
   - **Project Name**: FWM

   Upon saving, the `FWM` project will be created automatically, along with its configuration records, flavours, deployments, and predefined applications.

   Navigate to the **Release > Deployments** menu and observe that the deployments defined in the template have been imported.

   Click on the `FWM` line to access details. Take a moment to explore how each deployment is structured.

2. Build the Master Image

   Navigate to the **Master Images > Releases** menu and add a new release for the `FWM` configuration:

   - **Configuration**: FWM
   - **Version**: 1.0
   - **Release Notes**: Testing initial release.

   Click the `Save and continue editing` button.

3. Launch the Build

   Click on the `Launch build` button:

The server will begin building the Master Images (MGI). This process may take a few minutes as it downloads base packages and generates the filesystems.

Navigate to the **Master Images > Releases > FWM 1.0** menu to observe the build status.

Once builds complete successfully, you will observe that the MGI images have been generated for each defined flavour (e.g., `fwm-1.0-workstation.mgi`).

Images are published at the URL path `https://migasfree.local/pool/mgi/` (or the corresponding FQDN in your environment).

You may wonder at this point: how were these two flavours defined and the software assigned to each? It is actually very simple. Go to **Master Images > Flavours** and notice that the `FWM workstation` flavour has the `FLV-LXDE` tag associated with it. You can inspect the deployments linked to this tag under **Data > Tags**: click the three vertical dots to the right of `FLV-LXDE` and select `Deployments with included attributes 1`.

You will now see the `LXDE` deployment filtered. If you edit it to see how it is defined, you will notice that anyone assigned the `FLV-LXDE` attribute must have `firefox-esr`, `fonts-dejavu-core`, `fonts-freefont-ttf`, `lightdm`, `lxde-core`, and `migasfree-play` installed. This installs the desktop environment on top of the minimal base image defined in the [template](https://github.com/migasfree/project-templates/blob/main/fwm/dockerfile.j2) (which corresponds to the default flavour, `server`).

#### Step 2: Creating the Bootable USB with MCS

1. Download the MCS ISO image (`mcs-x.x.iso`) published in the server directory or from the official releases repository.
2. Plug a USB drive of at least 4 GB into your administration machine. To write the ISO image to the device, you can use graphical utilities such as [balenaEtcher](https://etcher.balena.io/) or [Rufus](https://rufus.ie/), or the `dd` command-line tool on GNU/Linux:

   ```bash
   sudo dd if=mcs-1.2.iso of=/dev/sdX status=progress
   ```

    *(Make sure to replace `/dev/sdX` with the correct identifier of your USB drive)*.

> With this step completed, you now have a bootable USB drive with MCS, ready to deploy master images on any computer on the network.

#### Step 3: Cloning FWM workstation onto the `VM-001` Virtual Machine

Now we will use the USB flash drive with MCS to boot and clone `FWM workstation` onto our client virtual machine `VM-001`.

1. Plug the bootable **MCS** USB drive into the lab host PC.
2. Run the following commands to create a raw VMDK virtual disk mapping directly to your physical USB drive:

   ```bash
   sudo VBoxManage createmedium disk   --filename ~/mcs-1.2.vmdk   --format VMDK   --variant RawDisk   --property RawDrive=/dev/sdX
   sudo chown $USER:$USER ~/mcs-1.2.vmdk
   ```

3. Attach the VMDK virtual disk to the `VM-001` virtual machine:

   Navigate to **Settings > Storage** and add the `mcs-1.2.vmdk` file as a hard disk on the SATA controller.

1. Start the `VM-001` virtual machine, press F12 during boot to access the boot menu, and select the USB drive.

1. Select the **Network Clone** option. You will see a message indicating that no MGI images were found on the server. This happens because, as you will recall, an MGI only becomes visible for network cloning once it is **promoted** (the *promoted* property we saw when discussing MGI generation). No problem: click OK, go to the **Settings** menu in MCS, and set **Promoted: false** to see unpromoted images. Since our lab has no DNS server of its own, also check the server address in **Settings** and enter the IP of the `manager` machine directly if MCS does not resolve `migasfree.acme.com`.

1. Now, select the **Network Clone** option again and the available images list will be displayed.

   Select the remote image **fwm 1.0-workstation**.

   The target disk sda (60 GB) appears, which is disk 1 where `CID-1` is currently installed with the `debian-gnu-linux-13` project. Select it.

   Set hostname to: **VM-001**

2. Finally, confirm the start of the cloning process. MCS will partition the disk, format filesystems, and download and extract the MGI image.

   Press `Yes` and do not leave—this takes less than a minute! Watch how MCS unpacks the system at high speed.

1. From the MCS menu, select **Poweroff** to shut down the virtual machine.

#### Step 4: Verification and First Boot

Once cloning is complete, remove the USB drive from **Settings > Storage** in VirtualBox, and start `VM-001` normally.

1. The system will boot directly into the fresh installation of the `FWM` project with the LXDE graphical environment.
2. Log in with username migasfree and password migasfree. These credentials were configured in the project template.

   > **NOTE:** Because disk `sda` was formatted during cloning, in this lab without a DNS server you need to add the `<IP_MANAGER> migasfree.acme.com` entry back to `/etc/hosts` (if it was not injected by the template’s provisioning script) so that `VM-001` can resolve the server after its first boot.

3. Let migasfree-play synchronize the virtual machine.
4. In the LXDE menu, open **System > migasfree-play**. Notice that you now have the software catalog available.

   Notice that you can install `gimp` without being root—try it!

   Do you know where applications are published? Very simple: in the migasfree web console under **Configuration > Applications**.

1. Now inspect computer `CID-1` in the migasfree web console by going to **Events > Migrations** to see when the project change took place. Even though you wiped the entire disk and installed `FWM`, the server recognizes the machine as the same `CID-1` (recording a migration instead of creating a new computer) because `migasfree-client` identifies the computer using the **hardware UUID (SMBIOS/DMI)** of the virtual machine, which does not change when reformatting the disk:

### Another success!

Congratulations! You have successfully completed the entire mass provisioning lifecycle: from declaring and building a Golden Image in the cloud/server, to flashing it onto a machine in seconds with MCS and watching it self-configure on first boot.

In this chapter, you have learned to:

- **Build Master Images (MGI)**: Import a project template and structure its configurations, flavours, releases, and builds.
- **Manage MGI visibility**: Use the *promoted* property to safely control which images are ready for production deployment.
- **Prepare boot media**: Create a bootable USB drive with **MCS** and configure it to deploy systems over the network or locally.
- **Execute unattended cloning**: Automate disk partitioning and image extraction in under two minutes per workstation.
- **Verify software self-service**: Confirm client self-registration and explore end-user application installation via `migasfree-play`.
- **Track migration history**: Review how migasfree logs every reinstallation in the computer’s central lifecycle history.

It has been an intense journey, but you made it! It is completely normal if many concepts feel new right now. In Part III of the book, we will break down each of these components in depth.

For now, in **Chapter 7** we will take the next logical step and address: how do we manage physical servers with migasfree?

## Packaging

> > Do not wait until the conditions are perfect to begin. Beginning makes the conditions perfect.
> > — Alan Cohen.

Having covered the **initial provisioning** phase in the previous chapter, we now face the ongoing challenge of systems administration: managing change throughout the lifecycle of workstations.

The goal of this chapter is to learn how to manage system and application configuration through **custom software packaging**, following a structured methodology that ensures traceability, reproducibility, and total control over changes.

We enter fully into **Software Configuration Management as a whole**. To see this entire process in practice, we will deploy a package that will install sample files (PNG, GIF, MP4, etc.) to help User Support Center ([CAU](https://en.wikipedia.org/wiki/help_desk)) staff verify file and application associations.

### The Traditional Way

Imagine receiving a change request to add sample files for multimedia extensions across all GNU/Linux desktops in your organization, so that support staff can test file associations.

Since you have not yet established how to deploy software to GNU/Linux desktops, you decide to copy the files manually to a few machines or distribute them via an ad-hoc script.

Now then, while you are on vacation, could a colleague easily answer the following questions?

- What changes have been made to a specific machine since May 1st?
- Who made the change?
- When were all those changes deployed to the machines?
- Which computers currently have a specific change applied?

Your colleague will hardly be able to answer these questions quickly and reliably.

And worse yet: what happens to computers that were turned off? They simply missed the script execution and remain in an inconsistent state.

You could have saved yourself a lot of effort by using configuration management tools. But let us see how we do it properly.

Integrity against change is not guaranteed with this method.

### The migasfree Way

Below, I propose the method for implementing configuration changes using migasfree:

> #### NOTE
> Use the wheel; do not reinvent it. By using the packaging system to deploy our configuration, we leverage the integrity that the package manager already provides.

I assume you have a **project manager** like [Redmine](https://www.redmine.org/) where you register change requests (or at least pretend you do) and that you have successfully completed the previous chapter.

> #### IMPORTANT
> Before continuing, verify that the `manager` virtual machine is running and accessible.
> All commands in this chapter will be executed in the `VM-001` virtual machine as the `root` user.

#### Your First Configuration Change

The first change to a **Software Configuration Item** (SCI) is the one that takes the most work, because it requires creating a package.

##### Request

Imagine receiving the following change request, which you log in your project manager:

> #### Project manager:
> Log: Copy various sample files: PNG, GIF, JPG, etc., into /usr/share/acme-test-files for the CAU.

The first thing you do is identify the affected SCI, that is, which package needs to be modified. Since no package exists yet to act on, assign the change request to a developer (lucky you, it is always you!) and log it in the change request:

> #### Project manager:
> Log: Create package **acme-test-files**
> Assigned to: *developer*.

##### Change (Packaging)

###### Packaging (#2)

As a developer, you need to create the configuration package `acme-test-files`.

```bash
sudo apt-get install unzip wget
wget https://github.com/migasfree/fun-with-migasfree-examples/archive/master.zip
unzip master.zip
cd fun-with-migasfree-examples-master
```

Observe the files we will include in the `acme-test-files` package:

```bash
ls -la acme-test-files/usr/share/acme-test-files/
```

###### Anatomy of the debian Directory

Before building, look at the `debian/` directory inside `acme-test-files`: that is where the package metadata and build rules reside:

- `control`: standard fields describing the package and its dependencies so the PMS can manage it (see [debian-policy](http://www.debian.org/doc/debian-policy/ch-controlfields.html) on `control fields`).

- `changelog`: chronological, versioned log of changes made in each package revision.
- `copyright`: licensing and authorship rights for the included files.
- `rules`: rules specifying how to build the binary package from its sources.
- `install`: list of files and target paths that the package will install.
  > #### NOTE
  > To learn more about Debian packaging, consult the [Debian New Maintainers Guide](http://www.debian.org/doc/manuals/maint-guide/index.es.html). On `rpm` systems (Red Hat, Fedora, Rocky Linux), this metadata lives in a single `SPEC` file (see [rpm.org](http://www.rpm.org/) and the [Fedora documentation](https://docs.fedoraproject.org/en-US/packaging-guidelines/)).

You now have the package source. Next, build the package. First, install the development tools:

```bash
sudo apt-get install devscripts gcc build-essential:native
```

And now, build the package:

```bash
cd acme-test-files
/usr/bin/debuild --no-tgz-check -us -uc
cd ..
```

Congratulations, the change is packaged in `acme-test-files_1.0_all.deb`!

###### Uploading the Change to the Server

Next, upload the newly built package to the migasfree server:

```bash
sudo migasfree upload -f acme-test-files_1.0_all.deb
```

- Enter username and password (packager credentials).
- Project: FWM
- Store: `acme` (a *Store* is the logical folder inside a project where you group packages by origin or purpose—for example, `acme` for in-house packages versus `third-party`—; you can pick an existing one or create it on the fly).

  ```text
  migasfree@VM-001:~/fun-with-migasfree-examples-master$ sudo migasfree upload -f acme-test-files_1.0_all.deb
  migasfree version: 5.0

  Config options: /etc/migasfree.conf
          Project: FWM (DEFAULT)
          Server: https://migasfree.acme.com (FILE)
          Auto update packages: True (DEFAULT)
          Manage devices: True (DEFAULT)
          Upload hardware: True (DEFAULT)
          Proxy: None (DEFAULT)
          Package Proxy Cache: None (DEFAULT)
          Debug: False (DEFAULT)
          Computer name: VM-001 (DEFAULT)
  User to upload at server: YD67skgwb1VM
  User password:
  Project to upload at server: FWM
  Store to upload at server: acme
  ```

Log the change in your project manager:

> ##### Log: Created package **acme-test-files_1.0_all.deb**
> Status: *resolved*.
> Assigned to: *release manager*

Congratulations! You made a configuration change and stored it safely on the server.

##### Release (Packaging)

Now you will see the perspective of the release manager responsible for deploying changes:

Access your server via a web browser. Notice that in `Alerts` you have an alert showing: `orphan packages`.

> #### NOTE
> All packages uploaded to the server that are not assigned to any deployment are considered orphan packages.

###### Releasing the Configuration Change

Now, you will release the change by creating a new *deployment*.

To do this, navigate to the **Release > Deployments** menu.

Click on the `+` button to `add a new internal deployment`:

- Name = `CAU test-files`
- Project = `FWM`
- Origin = `Internal`
- Available packages = `acme-test-files_1.0_all.deb`

  This field assigns the packages that the physical repository on the server will contain.

- Packages to install = `acme-test-files`

  This field lists the **names** of the packages that will be installed on client computers.

- Included attributes = `SET-ALL SYSTEMS`

  This indicates that all clients in the project will have access to this deployment.

Save the deployment.

Notice that in `Alerts`, you no longer have any orphan package.

Log and close the change request:

> ##### Log: Created package **acme-test-files_1.0_all.deb**
> Log: Released in Deployment **CAU test-files**.
> Request: *closed*.

###### Applying the Change

Apply the change to `VM-001`:

```bash
sudo migasfree sync
```

Notice that the command output displays `acme-test-files` in the list of installed packages.

You can verify that your sample files now reside in /usr/share/acme-test-files.

```bash
ls -la /usr/share/acme-test-files
```

#### Your Second Configuration Change

##### Request (Packaging)

A second change request arrives: your colleagues at the CAU liked the sample files and now request an SVG vector file.

> #### Log: Created package **acme-test-files_1.0_all.deb**
> Log: Add a sample SVG file for the CAU.

As always, you first identify the affected SCI: in this case, `acme-test-files`. On the change request, assign the developer and log:

> #### Log: Created package **acme-test-files_1.0_all.deb**
> Log: Modify package **acme-test-files** by adding the sample SVG.
> Assigned to: *developer*.

##### Change (Packaging #2)

Changes made to an already existing package are usually simpler:

###### Packaging (#3)

Download the SVG file from [<https://commons.wikimedia.org/wiki/File:Tux.svg>](https://commons.wikimedia.org/wiki/File:Tux.svg) to the `acme-test-files/usr/share/acme-test-files` directory:

```bash
wget https://commons.wikimedia.org/wiki/File:Tux.svg \
  -O acme-test-files/usr/share/acme-test-files/tux.svg
```

Edit the package file `acme-test-files/debian/changelog` to log the new version:

```bash
nano acme-test-files/debian/changelog
```

You will need to **add** these lines **to the top of the file**:

```text
acme-test-files (1.1) unstable; urgency=low

  * Added file tux.svg

 -- Alberto Gacías <alberto@migasfree.org>  Tue, 3 Feb 2026 18:25:00 +0100
```

Pay attention to:

- The package version **(1.1)**.
- Replacing **your name and email address**.
- Updating the **date and timestamp**.
  > #### NOTE
  > The format used in Debian package **changelogs** is **very strict**. Pay attention to spaces, line breaks, and dates.

One aspect not to overlook is *copyright* and licensing:

```bash
nano acme-test-files/debian/copyright
```

and add the copyright and license information for the tux.svg file.

```text
Files: tux.svg
Copyright: lewing@isc.tamu.edu Larry Ewing and The GIMP
License: https://creativecommons.org/publicdomain/zero/1.0/legalcode
```

Now, build the package:

```bash
cd acme-test-files
/usr/bin/debuild --no-tgz-check -us -uc
cd ..
```

Notice that the same package has been generated, but with version `1.1`:

```bash
ls -la *.deb
```

```text
-rw-r--r-- 1 root root 2338 feb  3 17:49 acme-test-files_1.0_all.deb
-rw-r--r-- 1 root root 2398 feb  3 18:27 acme-test-files_1.1_all.deb
```

###### Uploading the Change to the Server (Packaging)

```bash
sudo migasfree upload -f acme-test-files_1.1_all.deb
```

- Enter username and password.
- Project: FWM
- Destination store: (leave blank to upload to the default store)
  ##### Log: Created package **acme-test-files_1.0_all.deb**

  Log: Created package **acme-test-files_1.1_all.deb**

  Assigned to: *release manager*

##### Release (Packaging #2)

###### Releasing the Configuration Change (Packaging)

Notice how an `orphan package` appears in `alerts` again, because version 1.1 is not yet assigned to any deployment.

Navigate to **Release > Deployments** in the migasfree web console and edit the `CAU test-files` deployment:

Add package `acme-test-files_1.1_all.deb` to `Available packages`.

Save the deployment.

Log and close the change request:

> ##### Log: Created package **acme-test-files_1.0_all.deb**
> Log: Released **acme-test-files_1.1_all.deb** in Deployment **CAU test-files**.
> Request: *closed*.

###### Applying the Change (Packaging)

Run synchronization again:

```bash
sudo migasfree sync
```

Observe the software update in the command output:

```text
-> Software diff

{
    'installed': ['+acme-test-files_1.1_all.deb'],
    'uninstalled': ['-acme-test-files_1.0_all.deb']
}
```

Verify that the change has been applied:
: ```bash
  ls -la /usr/share/acme-test-files

  ```text

The `tux.svg` file we added in package version 1.1 should now be present.

## Auditing

Now your colleague would indeed be able to answer the following questions easily:

### What changes have occurred on computer `CID-1` and when?

In the migasfree web console go to **Data > Computers**. Edit computer `CID-1` and inspect the Software History:

The minus sign (-) indicates uninstalled packages and the plus sign (+) indicates installed packages.

### What was changed, who made the change, and when?

This information is embedded in the package metadata. To access it, query the package changelog:

Here you can see the history of changes (among other metadata):

### Which computers have the `acme-test-files-1.1` change installed?

Go to the **Release > Packages** menu, filter by the `acme-test-files` package. Open the relationships for `acme-test-files-1.1` (by clicking its three vertical dots) and you will see “Installed package [computer] 1”. Clicking it shows the list of computers with this package.

\\newpage

## Automation

In professional environments with dozens of configuration packages and multiple target distributions, manual packaging and uploading becomes a bottleneck.

### The GitOps Principle Applied to migasfree

When you apply this automation (known in the DevOps world as **GitOps**), your workflow follows three simple rules:

1. **Everything goes through Git**: Configuration files, scripts, and package rules are stored in a Git repository. No more editing files by hand over SSH on a machine or building one-off packages on your laptop.
2. **A teammate reviews before publishing**: Instead of touching the main branch directly, you propose the change (via a *Merge Request* or *Pull Request*) so another administrator can review and approve it before it goes to production.
3. **Automated build and upload**: When you tag a new version in Git (for example, `v1.2.0`), the automation server (GitLab CI or GitHub Actions) builds the `.deb` or `.rpm` package the exact same way every time and automatically uploads it to migasfree with `migasfree upload`.

This automation can be implemented with tools such as **GitLab CI** or **GitHub Actions**. You have a complete `.gitlab-ci.yml` and `Dockerfile` recipe for migasfree v5 in the [Recipes](annex01-recipes.md#recetario), and the packaging environment variables reference in [Client Settings](reference-client.md#cliente).

In real production environments—such as the Zaragoza City Council or the [Vitalinux](https://docs.vitalinux.educa.aragon.es/info/) project—this automated cycle works connected directly to the issue tracker:

![Real change request ticket in Vitalinux's Redmine support system](_static/chapter07/vitalinux-support.png)

 **A change request in Vitalinux using Redmine**

The image shows a **real request** to [Vitalinux Support](https://soporte.vitalinux.educa.aragon.es/projects/vitallinux-dga-soporte) with its tracking and resolution via CI/CD. In this specific case, a desktop wallpaper change was requested for all computers at the Tenerías Early Childhood and Primary School in Zaragoza so it would appear only between November 24 and 29. The [change](https://gitlab.vitalinux.educa.aragon.es/vitalinux-devops/vx-dga-l-conf-centro-ceiptenerias/-/commit/3b16cec8e46a1fa0e54d4a4a57fdeb85c5451e26) requested by Daniel was made to the [vx-dga-l-conf-centro-ceiptenerias](https://gitlab.vitalinux.educa.aragon.es/vitalinux-devops/vx-dga-l-conf-centro-ceiptenerias) package and tagged as version `1.0-18` on November 20, 2024 by Arturo. Upon tagging it, [CI/CD](https://gitlab.vitalinux.educa.aragon.es/vitalinux-devops/vx-dga-l-conf-centro-ceiptenerias/-/blob/1.0-18/.gitlab-ci.yml) automatically built the package for both `vitalinux18` and `vitalinux3x`, releasing them into the `repo-ceip-tenerias-zaragoza` deployments. You can view the GitLab jobs [here](https://gitlab.vitalinux.educa.aragon.es/vitalinux-devops/vx-dga-l-conf-centro-ceiptenerias/-/pipelines/3729).

Arturo **focused exclusively** on modifying the package files, tagging the new SCI version, and logging it in the change request. The rest happened automatically thanks to CI/CD and migasfree. If you want to explore other Vitalinux packages, follow this [link](https://gitlab.vitalinux.educa.aragon.es/explore).

\\newpage

## Methodology

Once you understand packaging and distribution, it pays to always follow the same order in three separate steps and avoid mixing problems: at each stage, focus only on the current task and forget about the rest.

1. **Solve it first on a test machine**: On a virtual machine, figure out which files need to be modified or which commands work until you verify the change behaves as expected. At this stage, forget about packages and migasfree.
2. **Put it in a package**: Once you know exactly what works, focus solely on packaging those files and scripts so they install cleanly and unattended without errors.
3. **Decide who gets it and when**: With the package uploaded to the server, focus on choosing which computers should receive it (attributes) and on which date or time window (schedule).

Separating the work like this saves you headaches if you administer the fleet on your own, and lets you divide tasks cleanly when working as a team:

* **OS and application specialists**: Focus on local research, diagnosing issues, and designing solutions.
* **Packagers**: Specialize in automating, building, and integrating solutions into standard packages.
* **Release managers / Server administrators**: Manage rollout strategies, pilot testing, and progressive fleet deployments.

## Conclusion

Although **packaging SCIs** requires an initial effort, the benefits you gain more than justify using this approach:

* You will have more stable systems.
* It allows you to track and control changes systematically.
* And you will significantly improve incident resolution times.

### Benefits of Creating Configuration Packages

* Configuration remains encapsulated.
* Configurations can be easily rolled back.
* Facilitates pre-deployment testing.
* Facilitates secure configuration distribution.
* Provides integrity against configuration drift and change.

### Disadvantages of Configuration Packaging

* Requires higher initial effort than quick scripting, as packaging rules and standards must be followed.

### Benefits of Using migasfree

Using *migasfree* for *Release Management* enables you to:

* Control who receives changes and from what moment.
* Maintain centralized auditing:
  * Computer inventory.
    * Hardware.
    * Software (current and historical).
  * Change inventory.
  * and several other capabilities that will be unveiled in subsequent chapters.

In this chapter we performed the entire process manually on purpose: building the package, modifying it, uploading it to the server, and releasing it. Understanding these mechanical steps without abstracting them away from the start is essential to grasping what happens behind the scenes and prepares you for the jump to CI/CD automation we just saw.

With the packaging cycle mastered, in the next chapter we will examine how client computers interact with the server during synchronization.

## Evolution

> > Freedom is not the ability to choose from among a few imposed options, but rather having control over your own life.

> > — Richard Stallman.

In the previous chapter, we put into practice the fundamentals of Software Configuration Management (SCM) by creating and deploying our first configuration package: acme-test-files.

However, administering a fleet of computers in the real world poses a fundamental double challenge:

1. **Evolution of the base distribution**: The operating system (Debian, Ubuntu, Red Hat…) releases security updates, package changes, and new software versions continuously.
2. **Evolution of the organization**: Your entity needs to adapt policies, change corporate servers, customize applications, and deploy internal developments at its own pace.

Here comes the classic problem every Linux administrator faces: how do you keep your custom configuration files without the next `apt upgrade` overwriting them or leaving them half-baked?

In this chapter you will learn how to solve this using the **file diversion** technique (`dpkg-divert`) inside your own packages, and you will see how to combine fast changes on already installed computers with periodic updates to the master image for new machines.

All commands in this chapter will be executed in the `VM-001` virtual machine as the `root` user.

### Investigating migasfree-client

Let us first inspect the migasfree client configuration file in `/etc/migasfree.conf`:

```bash
less /etc/migasfree.conf
```

```text
[client]
# Computer_Name = mci-builder
Project = FWM
Server = migasfree.acme.com
```

We see that only the project and server are configured.

Now let us see which package owns this file:

```bash
dpkg-query -S /etc/migasfree.conf
```

```text
dpkg-query: no path found matching pattern /etc/migasfree.conf
```

No package installed it; it was created on the fly during the manual configuration process in Chapter 5.

> #### NOTE
> **How does dpkg-query respond when a file does belong to a package?**
> If we had queried for a file registered in the package manager database (for instance, `/etc/adduser.conf`), `dpkg-query` would have returned:

```text
$ dpkg-query -S /etc/adduser.conf
adduser: /etc/adduser.conf
```

> This indicates that `/etc/adduser.conf` belongs to package adduser.
> Conversely, returning the message `no path found matching pattern` confirms that the file is not managed by the packaging system, leaving it exposed to overwriting or accidental modification without auditability.

Next, we will configure this file using Debian packaging.

> #### NOTE
> In version 4 of migasfree-client, `/etc/migasfree.conf` did belong to the package `migasfree-client`. However, from version 5 onwards, this file is not included in the package in order to facilitate its customization via dedicated corporate packages.

### acme-migasfree-client

Just as you did with `acme-test-files` in Chapter 7, you can use the example package `acme-migasfree-client` available in the repository.

In the `VM-001` virtual machine, navigate to the `~/fun-with-migasfree-examples` directory.

> > #### NOTE
> > If you have not downloaded fun-with-migasfree-examples yet, execute the following command:

```bash
wget https://github.com/migasfree/fun-with-migasfree-examples/archive/master.zip
unzip master.zip
cd fun-with-migasfree-examples-master
```

```bash
cd ~/fun-with-migasfree-examples-master
```

Enter the `acme-migasfree-client` directory and inspect its content:

```bash
cd acme-migasfree-client
ls -la
```

```text
total 4
drwxrwxr-x 5 alberto alberto 4096 jun 18 20:54 .
drwxrwxr-x 4 alberto alberto 4096 jun 18 21:04 ..
drwxrwxr-x 3 alberto alberto 4096 jun 18 20:54 debian
drwxrwxr-x 3 alberto alberto 4096 jun 18 20:54 usr
```

#### Metadata

As you saw in Chapter 7 (Packaging), the `debian/` directory gathers the package metadata and build rules (`control`, `changelog`, `copyright`, `rules`, and `install`). If you wish, adapt your name and the current date there before moving on to the lifecycle scripts.

#### Scripts

Now inspect the `postinst` and `prerm` maintainer scripts. Their names indicate when they execute during the package lifecycle:

- `postinst` immediately after package installation.
- `prerm` immediately before package removal.

Now inspect the contents of `postinst` and `prerm` inside `debian/`; this is where `dpkg-divert` is called to perform a **file diversion**:

```bash
# Fragmento relevante de debian/postinst
#!/bin/sh
set -e

case "$1" in
    configure)
        _FILE=/etc/migasfree.conf
        dpkg-divert --add --package acme-migasfree-client --rename \
           --divert $_FILE.orig $_FILE
        [ ! -e $_FILE -o -L $_FILE ] && \
           ln -sf /usr/share/divert$_FILE $_FILE
    ;;
esac

#DEBHELPER#
exit 0
```

```bash
# Fragmento relevante de debian/prerm
#!/bin/sh
set -e

case "$1" in
    remove|upgrade|deconfigure)
       if [ "remove" = "$1" ]; then
          _FILE=/etc/migasfree.conf
          [ -L $_FILE ] && rm $_FILE
          dpkg-divert --remove --package acme-migasfree-client --rename \
             --divert $_FILE.orig $_FILE
       fi
    ;;
esac

#DEBHELPER#
exit 0
```

Look at its main options: `--add` and `--remove` create or remove the diversion for the package given in `--package`, `--rename` moves the existing file on disk right away, and `--divert` sets the backup path (`/etc/migasfree.conf.orig`), while `ln -sf` links the active file to `/usr/share/divert/etc/migasfree.conf`.

The diversion instructs the distribution package manager (`dpkg`) to redirect any access, update, or installation targeting `/etc/migasfree.conf` towards an alternative path (e.g., `/etc/migasfree.conf.orig`).

This makes `dpkg-divert` the **perfect coexistence mechanism**:

- It allows the upstream distribution to keep updating packages and applying security patches without throwing conflicts.
- It ensures that our corporate customizations are never overwritten during operating system upgrades.
- If we uninstall the corporate package in the future, the `prerm` script removes the diversion, cleanly restoring the original configuration file.

Thus, the configuration file `/etc/migasfree.conf` becomes governed exclusively by our corporate package.

> #### NOTE
> **A universal pattern for any application**: The packaging and diversion technique demonstrated here with `migasfree-client` applies identically to any other software configuration (Apache, SSH, LibreOffice, GIMP, pam.d, etc.).
> #### NOTE
> **Is there an equivalent to dpkg-divert in RPM systems (Red Hat, Fedora, SUSE)?**
> In the RPM ecosystem, **there is no native command or database register equivalent to dpkg-divert**.
> To achieve a similar effect on RPM-based distributions, administrators rely on alternative strategies:
> * **Modular configuration directories (\*drop-in\* or `.d`)**: The modern standard in systemd, sshd, and sudoers (e.g., /etc/sudoers.d/), allowing corporate files to be added without touching base files.
> * **Emulation via \*scriptlets\* in the `SPEC` file**: Renaming and backing up files in `%pre` and restoring them in `%postun`.
> * **The `alternatives` system**: Manages dynamic symbolic links when multiple implementations of the same command or file coexist.

#### Building, Testing, and Uploading the Package

Now modify the file `usr/share/divert/etc/migasfree.conf` with your organization’s settings:

```bash
cat <<EOF > usr/share/divert/etc/migasfree.conf
[client]
Project = FWM
Server = migasfree.acme.com
EOF
```

Now build the package:

```bash
/usr/bin/debuild --no-tgz-check -us -uc
```

With this, you will have a package that configures the migasfree client for your organization.

```bash
sudo apt install ../acme-migasfree-client_1.0_all.deb
```

Notice that upon installing the package, you are notified that the diversion is added.

```text
Adding 'diversion of /etc/migasfree.conf to /etc/migasfree.conf.orig by acme-migasfree-client'
```

Verify that the `Server` and `Project` settings are correct.

```bash
cat /etc/migasfree.conf
```

Also verify that the file now belongs to package `acme-migasfree-client` using `dpkg-query -S`:

```bash
dpkg -S /etc/migasfree.conf
```

```text
diversion by acme-migasfree-client from: /etc/migasfree.conf
diversion by acme-migasfree-client to: /etc/migasfree.conf.orig
```

Upload the package to our migasfree server to make it available for deployment:

```bash
sudo migasfree upload -f acme-migasfree-client_1.0_all.deb
```

- Enter the username and password for the migasfree web console.
- Project: FWM
- Store: acme

### Deployment (Packaging)

We will now instruct the system that all computers in the **FWM** project must install the `acme-migasfree-client` package.

Navigate to **Release > Deployments** in the migasfree web console. Edit the deployment corresponding to your project.

Add package `acme-migasfree-client_1.0_all.deb` to available packages.

In packages to install, add the package name `acme-migasfree-client`.

Save the changes.

To verify live convergence end to end on `VM-001`, first remove the manually installed package (you will see `prerm` remove the diversion and restore `/etc/migasfree.conf.orig`), and then synchronize with the server:

```bash
sudo apt remove acme-migasfree-client
sudo migasfree sync
dpkg -S /etc/migasfree.conf
```

In the output you will see that migasfree automatically downloads and installs `acme-migasfree-client` from the `FWM` project deployment and re-applies the diversion on `/etc/migasfree.conf`.

### Continuous Evolution

At this point, we have created a new corporate configuration and deployed it to machines in production.

migasfree resolves this challenge through a **two-speed continuous evolution architecture**:

1. **Fast speed: Dynamic live evolution (migasfree)** Production machines receive packages, updates, and configuration adjustments on the fly via client synchronization, without requiring reinstallation.
2. **Consolidation speed: Cold baseline evolution (MGI + MCS)** Over time, accumulating too many post-deployment packages on a base master image increases installation time on new machines.

   To prevent this degradation, the administrator periodically consolidates successful deployments directly into the base template (`project-templates`), creating a new release in MGI (e.g., Release 1.1).

When promoting **Release 1.1** in MGI from the web console under **Master Images > Releases**, newly provisioned machines cloned with MCS will already incorporate all updates natively.

This circular workflow closes the Software Configuration Management lifecycle: fast agile evolution on the fleet via migasfree, consolidated periodically into the master baseline via MGI.

### Summary (Packaging)

You now know how to protect corporate files with `dpkg-divert` so official updates never overwrite them, distribute those changes with `migasfree upload`, and decide when to fold accumulated updates into a new Golden Image (MGI) so new computers start up to date.

That completes **Part II (Getting Started)**: your lab is up and running and you have walked through the full SCM cycle from end to end. In Part III: Administration we dive into production details—the server and its *stack*, daily governance from the console, and the client ecosystem on Linux and Windows—before moving on to high availability and observability in Part IV (Production).

## III. Administration

After establishing the theoretical foundations of SCM in Part I and deploying a laboratory environment in Part II, you now have the necessary basis and a clear vision of migasfree. The time has come to make the leap into the operational arena. In this third part, we will focus entirely on the **how**: we will explore in depth the operation, administration, and daily use of the system in real production scenarios.

> **NOTE:** **Scaling up: from laboratory to real architecture**

In Part II we used a simplified test environment so that you could experiment immediately. From this point on, we leave the simplifications behind: we will delve into the formal architecture of migasfree v5 governed by microservices, mTLS cryptographic security, robust relational databases, and orchestration with Docker Swarm. Buckle up, because we are entering a whole new dimension.

We will start by examining the server architecture and the infrastructure orchestration with Docker Swarm (`migasfree-swarm`), analyzing in detail the services that make up the migasfree v5 *stack* (proxy, core, manager, database, datastore, PMS, tunnels, etc.).

Before diving into the details, remember that this step marks the definitive transition from the experimental lab to a robust production infrastructure, where each component must be operated and monitored using best practices.

Next, we will delve into the heart of centralized management: the administration web console. You will learn to model configuration through attributes, singularities, and formulas, to govern peripherals and printers, and to structure projects, repositories, and declarative deployment policies. You will complete the modeling by defining the base system with **Master Images** (MGI) and their build engines.

From the client machines’ perspective, we will break down the components that make client convergence possible: the `migasfree-client` synchronization engine, secure remote access through `migasfree-agent`, and the self-service catalog for the end user with `migasfree-play`. Likewise, we will address the management of heterogeneous client groups by integrating the Windows environment (with `windows-package-tool` and `lshw-windows-emulator`) and the massive deployment of the base system with the **MCS** cloning system.

To make reading easier, the content is divided into **three blocks** of topics:

- **A. Server**: server architecture and Docker Swarm orchestration.
- **B. Modeling**: web administration console and declarative configuration modeling.
- **C. Client**: workstations, heterogeneous fleet management, and mass provisioning of the base system.

This **Administration** part is conceived as your continuous reference manual. I suggest approaching it with patience and the console open: proceed step by step, experiment with each concept, and you will master the platform, making migasfree the automation engine of your organization.

Go ahead, make yourself at home!

## A. Server

You have left the lab behind and are now stepping into the real **server infrastructure** of migasfree: the physical and logical foundation that supports the entire system.

Across two chapters you will explore the formal architecture of migasfree v5 and the mechanisms that keep it running:

- Chapter 9 (Infrastructure): orchestration with **Docker Swarm**, HTTPS and mTLS certificate management, and service lifecycle governance using the `migasfree-swarm` tool.
- Chapter 10 (Stack): a monograph on the services comprising the migasfree v5 stack (proxy, core, manager, database, datastore, PMS, tunnels, etc.), detailing their ports, administration consoles, and diagnostic techniques.

By the end of this block, you will understand how each piece fits into the cluster and the role it plays in the lifecycle of packages and configurations. With that foundation in place, we can proceed to the next phase: the command center where the entire organization is modeled and governed.

## Infrastructure

> > A complex system that works is invariably found to have evolved from a simple system that worked.
> > — John Gall.

After laying down the SCM foundations in Part I and building the lab, creating packages, and testing the change cycle in Part II, it is time to dive into the **server infrastructure** in production. Reflecting its own evolution, version 5 of migasfree adopts a containerized architecture built on **Docker Swarm**, managed from the command line with `migasfree-swarm`.

In this chapter you will examine the overall architecture of the migasfree server, how Docker Swarm orchestration works, HTTPS certificate and mutual TLS (mTLS) management, and how to use the migasfree-swarm tool to govern the service lifecycle.

### Docker Swarm

[Docker Swarm](https://docs.docker.com/engine/swarm/) is Docker’s native orchestration and container clustering engine. Together with [Kubernetes](https://docs.docker.com/), it represents one of the industry standards for managing containerized applications in production.

Unlike other more complex orchestration platforms like Kubernetes, Docker Swarm stands out for its operational simplicity, low memory footprint, and native integration into the Docker daemon, requiring no heavy external infrastructure.

Its core operational pillars are:

- **Manager and Worker Nodes**: *Manager* nodes run the cluster: they store the shared configuration (synchronized among themselves using the Raft protocol) and decide which machine starts each container. *Worker* nodes execute the containers assigned to them.
- **Services and automatic recovery**: Instead of launching standalone containers, you define *services* (for example, “2 active replicas”). If a container fails or a server goes down, Swarm automatically spins up a replacement on a healthy node (*self-healing*).
- **Virtual networks between nodes (Overlay Networks)**: An encrypted internal network that links all containers together even if they live on different physical servers, as if they shared a private *switch*.
- **Native Secrets Management (Docker Secrets)**: A high-security mechanism that encrypts sensitive data (passwords, TLS certificates, database keys) at rest in the Raft log and mounts them in-memory (tmpfs) exclusively inside authorized containers.

The migasfree suite adopts Docker Swarm in version 5 precisely for that practical balance of power, security, and simplicity: it lets you deploy anything from a single test server to a high-availability production cluster.

#### Docker Swarm vs. Kubernetes

Choosing an orchestrator always involves a trade-off between platform capabilities and operational cost. It is worth looking honestly at what you gain and what you give up by adopting **Docker Swarm** instead of **Kubernetes** in a corporate SCM infrastructure:

| Criterion                            | Docker Swarm (migasfree v5)                                                                                                                                 | Kubernetes                                                                                                                                |
|--------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| **Team and learning curve**          | Designed for 1–5 generalist system administrators; native Compose syntax and an operational deployment in minutes.                                          | Usually requires dedicated staff just to maintain the platform and learn many new moving parts.                                           |
| **Resource consumption**             | Very lightweight; ideal for *on-premise* servers with modest CPU and RAM.                                                                                   | Consumes significantly more CPU and RAM just to keep its own internal management, networking, and storage services running.               |
| **Advanced capabilities and limits** | Does not automatically add or remove replicas based on CPU load, nor does it offer fine-grained internal firewalls between containers or custom extensions. | The standard in major public clouds (AWS, Google Cloud, Azure), featuring demand-based autoscaling and a massive ecosystem of extensions. |
| **Long-term maintenance**            | Simple, predictable updates managed through `migasfree-swarm`.                                                                                              | Frequent API version churn and cluster upgrades every few months.                                                                         |

A workstation management platform does not need to spin up hundreds of disposable services every minute; it needs to keep a stable set of containers running for years with the lowest possible maintenance effort. That is why migasfree v5 bets on Docker Swarm. Keep one detail in mind, though: if your organization already runs everything on Kubernetes with a dedicated team, you will keep migasfree separate on its own server or Docker Swarm cluster.

### migasfree Cluster

The following diagram illustrates the general layout of nodes, internal communication channels, and storage persistence in a production migasfree cluster:

As shown in the diagram, the cluster architecture relies on three structural principles:

- **Routing and Termination at the Gateway**: The `proxy` service listens on standard ports (443 and 80), acting as the secure contact point for external clients and routing requests internally over the overlay network.
- **Each kind of data on the storage that suits it best**: Not everything is stored the same way, because a package repository and a database have very different speed requirements:
  - **Shared files** (packages, repositories, keys, and master images): go on an NFS shared folder accessible from all nodes (or on local disk if you only have one server).
  - **Redis (`datastore`)**: requires low latency, so it uses local disk and is always pinned to the *Manager* node.
  - **PostgreSQL (`database`)**: uses local disk on single-node installations. In high-availability clusters, you can replicate it across nodes with `pgpool` or point to an external PostgreSQL server (we will cover this in detail in Chapter 20).

In a multi-server deployment, the cluster typically has one *Manager* node and several *Worker* nodes:

- **Worker** nodes do the heavy lifting and you can add more as your fleet grows: they run the web, repository, and background task services (such as `core`, `public`, `worker`, `pms`, or `tunnel`), as well as the ingress `proxy` and database replicas.
- The **Manager** node coordinates the cluster and hosts the fixed control and shared-memory components (`manager`, `portainer`, and Redis/`datastore`).

With this same design you can start on a single server (as in the Chapter 5 lab) and add *Worker* nodes later without reinstalling anything. In Chapter 20, we will look at sizing this topology, mounting shared NFS storage, and hardening perimeter load balancing in production; next, in the following chapter, we will examine exactly what each service in the *stack* does.

> **NOTE:** In the current suite version, the cluster topology supports single-node deployments for small-to-medium environments and multi-node clusters sharing an NFS storage backend for large enterprises.
> **WARNING:** **Single point of failure (SPOF) and Raft quorum in true high availability:**

In Docker Swarm, for cluster control to survive the loss of a *Manager*, you need an odd number of them (at least 3, so at least 2 maintain a majority; with 2 *Managers*, losing one still locks the cluster).

Since migasfree v5 currently operates with **a single Manager node**, here is what happens in practice if a failure occurs:

- **If a Worker node goes down**: nothing serious happens; Swarm detects the outage and brings its containers up on another available *Worker*.
- **If the Manager node goes down**: the services pinned to it (Redis/`datastore` and the administration consoles) stop working, and Swarm can no longer launch or reschedule new containers, although those already running on the *Workers* will keep running for a while.

As a practical mitigation, host the *Manager* on a high-availability hypervisor cluster (such as Proxmox or VMware with automatic restart), separate PostgreSQL using Pgpool-II or an external server (Ch. 20), and keep verified backups of `cluster.conf`, database dumps, and the NFS share to rebuild the *Manager* in minutes (Ch. 21).

### migasfree-swarm (Infrastructure)

Cluster lifecycle administration, stack deployments, SSL/TLS certificate issuing, and backup routines are unified under the CLI tool `migasfree-swarm`.

Invoking the command with `--help` displays the complete operational menu:

```bash
sudo migasfree-swarm --help
```

```text
Usage:
  migasfree-swarm <command>

Available commands:
  deploy                 Deploy a migasfree stack
  undeploy               Undeploy a migasfree stack
  redeploy               Perform undeploy + deploy
  deploy-all             Deploy all migasfree stacks
  undeploy-all           Undeploy all migasfree stacks
  redeploy-all           Perform undeploy + deploy for all migasfree stacks
  consoles-dev           Enable development consoles
  consoles-pro           Disable development consoles
  secret                 Show the "secrets" for console access
  config                 Configure the swarm cluster
  pull                   Pull all images
  url-admin-certificate  Generate a one-time URL to create a client certificate
                         for administration console access
  join-worker            Add a worker node to the cluster
  leave                  Leave the Swarm cluster
  backup                 Backup database (PostgreSQL) and datastore (Redis) dumps
  restore                Restore database (PostgreSQL) and datastore (Redis) dumps
  prune                  Remove dangling images from the node
  info                   Show cluster and stack information
```

These commands are operationally structured into four main areas:

- **Deployment and Lifecycle**: Commands such as `deploy`, `undeploy`, `status`, and `restart` to govern stack runtime state.
- **Security and Consoles**: Commands such as `consoles-dev`, `consoles-pro`, `admin-url`, and `credentials` to manage administrative access, diagnostic portals, and mTLS certificates.
- **Topology Management**: Subcommands such as `join-worker`, `leave-worker`, and node scaling routines.
- **Maintenance and Backup**: Commands such as `backup`, `restore`, `pull`, and `prune`.

#### Cluster Storage Configuration

Before deploying services for the first time, you must define the persistence backend (local filesystem or shared NFS mount):

```bash
sudo migasfree-swarm config
```

This interactive command generates the global cluster configuration file (`cluster.conf`) where storage types, server FQDNs, and stack parameters are stored.

> #### NOTE
> **Coming from a migasfree v4 installation?** If you are migrating a legacy server, once the v5 stack is deployed and running you can import your database and stores by cloning `migasfree-swarm` on the *Manager* node (`migration/` directory) and following the procedure detailed in Chapter 21.

#### Stack Deployment

Once cluster storage is configured, deploying the service stack is achieved with a single command:

```bash
sudo migasfree-swarm deploy
```

During initial deployment, the interactive wizard will prompt for the target stack name (e.g., `migasfree` or `pro`) and the server FQDN.

#### System Health Monitoring

To inspect the overall health of the cluster at a glance, execute:

```bash
sudo migasfree-swarm info
```

```text
Swarm Cluster Status
====================
  Status:     active
  Node Role:  Manager
  Nodes:      1 (1 managers)

  Nodes Detail:
    ID                         Hostname             Role       Status     Availability
    yujmm05lqfzkp8dhi4434focw  server               manager    ready      active

Deployed Stacks
===============
  • pro             -> https://migasfree.acme.com
    Services: 21/21 running
```

This output provides a consolidated overview divided into two functional sections:

- **Swarm Topology Status**: Displays the local node role (*Manager* or *Worker*), cluster state, and active nodes.
- **Deployed Stacks**: Lists each active stack along with the real-time replica status of all microservices (1/1 indicates a healthy service).

#### Service Upgrades and Redeployment

One key advantage of the clustering model is updating services without interrupting ongoing client operations:

```bash
sudo migasfree-swarm redeploy core
```

Docker Swarm will perform a rolling update, transparently replacing old instances with new ones.

#### mTLS Administration

Mutual TLS (mTLS) authentication is an advanced security mechanism where both client and server authenticate each other via digital X.509 certificates.

In the migasfree v5 architecture, mTLS protects administrative web consoles and sensitive REST APIs against unauthorized access, even in hostile network environments.

```bash
sudo migasfree-swarm redeploy
```

With mTLS active, issuing an administrator certificate requires no external CA tools:

```bash
sudo migasfree-swarm url-admin-certificate
```

When executing this command on the *Manager* node, the interactive wizard will request:

1. **Stack**: Name of the cluster stack (for instance, `pro`).
2. **User**: Name or *Common Name* (CN) of the administrative user (e.g., `alberto`).
3. **Validity**: Certificate validity period in days (default: 7305 days).

After entering these parameters, the tool generates a secure one-time download URL:

```text
{
  "url": "https://migasfree.dominio.org/manager/v1/public/mtls/admin-requests/a1b2c3d4..."
}
```

This URL must be provided to the administrator user so they can open it in their web browser. Once there, they can download their personal digital certificate and import it into the browser, after which the token is automatically invalidated. In Chapter 20, we will review recommendations on validity periods, revocation, and the mTLS threat model in production.

#### Credentials and User Management

During stack initialization, `migasfree-swarm` automatically creates cryptographically random credentials for root system services.

To query these infrastructure credentials on the *Manager* node, execute:

```bash
sudo migasfree-swarm secret
```

This command extracts and prints the bootstrap master credentials on the console:

> **IMPORTANT:** **Principle of Least Privilege:** Master bootstrap passwords should never be shared among administrative staff.

To grant access to additional administrators, helpdesk technicians, or automated systems, create dedicated individual accounts in the migasfree web console under **Security > Users**.

#### Pull and Prune

Managing local storage across cluster nodes is kept tidy via dedicated maintenance routines:

- **Proactive Image Pulling**: Pre-download container images across all nodes before performing upgrades by executing `migasfree-swarm pull`.

  ```bash
  sudo migasfree-swarm pull
  ```

- **Disk Space Cleanup**: Clean up obsolete container images, build caches, and untagged volumes by running `migasfree-swarm prune`.

  ```bash
  sudo migasfree-swarm prune
  ```

#### Server HTTPS Certificates

The `proxy` service acts as the secure cluster gateway, terminating TLS on port 443.

Two operational modes are supported depending on organizational requirements:

- **Manual or self-signed (`manual`)**: Default mode. If you do not provide your own certificate, the system automatically generates a self-signed TLS certificate on startup (useful for development and testing environments). In production with a corporate CA or commercial certificate, simply place the unified PEM file (combining the server certificate, intermediate chain, and private key) in the volume path `/var/lib/docker/volumes/migasfree-swarm/_data/certificates/${STACK}/server/${FQDN}.pem` with `600` permissions.
- **Automated Let’s Encrypt (`auto`)**: Recommended for environments with a public domain name and direct Internet access on ports 80/443.

To apply any change to the HTTPS certificate mode, edit the `stack.conf` file and redeploy the stack (Server Settings and Chapter 20):

```bash
sudo migasfree-swarm redeploy
```

#### Safe Infrastructure Shutdown

If you ever need to stop the entire stack while ensuring database consistency and preventing data corruption:

```bash
sudo migasfree-swarm undeploy
```

### Quick Operations from the CLI

In addition to deploying and updating services, `migasfree-swarm` provides direct commands for three recurring operational tasks (whose full procedures are covered in Part IV):

- **Node scaling**: add or remove *Worker* nodes backed by shared NFS storage using `sudo migasfree-swarm join-worker` (which outputs the `docker swarm join` command) and `sudo migasfree-swarm leave`, checking status with `sudo migasfree-swarm info`. See Chapter 20 (High Availability) for multi-node design.
- **Diagnostic consoles**: temporarily enable auxiliary web consoles at `https://<FQDN>/status` with `sudo migasfree-swarm consoles-dev` and disable them when done using `sudo migasfree-swarm consoles-pro` (see Chapter 22 (Observability)).
- **Quick backups**: run manual PostgreSQL and Redis dumps and restores with `sudo migasfree-swarm backup <STACK> [NAME]` and `sudo migasfree-swarm restore <STACK> [NAME]` (the full 3-2-1 policy and disaster recovery plan are covered in Chapter 21 (Operations)).

### Summary (Infrastructure)

With Docker Swarm and `migasfree-swarm` you now master the server lifecycle: separating *Manager* and *Worker* roles, managing HTTPS and mTLS certificates, adding nodes, opening on-demand consoles, and running quick backups with `backup` and `restore`.

In Chapter 10 (Stack) we will go one level deeper to see what each migasfree v5 container does under the hood and how to troubleshoot it.

## Stack

> Great things are not done by impulse, but by a series of small things brought together.
> — Vincent van Gogh

After seeing in the previous chapter how Docker Swarm orchestrates the cluster via `migasfree-swarm`, it is time to look inside the containers that bring migasfree v5 to life. It is not a single monolith, but a set of specialized services communicating over an encrypted private network.

In this chapter you will see the five functional planes of the *stack* and how they collaborate end to end when a computer synchronizes, a package is published, or a remote session is opened. The full list of `stack.conf` variables is detailed in Server Settings, and reading charts, logs, and diagnostic consoles lives in Chapter 22 (Observability).

### Functional Map of migasfree v5 Stack Services

| Functional plane                    | Services                                                 | Primary role                                                    | Access                |
|-------------------------------------|----------------------------------------------------------|-----------------------------------------------------------------|-----------------------|
| **Perimeter and access**            | `proxy`, `certbot`                                       | TLS/mTLS termination, network ACLs, and ACME renewal            | `/status`             |
| **Interfaces and APIs**             | `console`, `core`, `manager`                             | Web console, data model/REST API, and admission/telemetry       | `/`, `/docs/`         |
| **Asynchronous processing**         | `worker`, `beat`                                         | Inventories, deployment precomputation, and periodic tasks      | Flower at `/status`   |
| **Persistence and distribution**    | `database`, `pgpool`, `datastore`, `datashare`, `public` | PostgreSQL, pooling, Redis, shared volumes, and Nginx           | `/status`, `/public/` |
| **Cross-platform, tunnels, and AI** | `pms-*`, `tunnel`, `tda`, `mcp-server`                   | Multi-OS metadata, mTLS tunnels, Mapper graphs, and MCP gateway | `/tunnel`, `/status`  |

In addition to these five planes, `migasfree-swarm` deploys **Portainer** separately to monitor Swarm containers and registries.

### How services collaborate: three end-to-end flows

Before inspecting each plane separately, look at how the containers interact in the platform’s three core operations:

1. **Client computer synchronization**: The client opens a connection to `proxy` ([HAProxy](https://www.haproxy.org/)), which verifies the mTLS certificate, enforces rate limits, and forwards the request to `manager` (the admission “gatekeeper”). If the server is not saturated according to thresholds in Redis (`datastore`), `manager` passes traffic to `core` (Django), which queries `pgpool`/`database` for the attributes, repositories, and deployments assigned to the machine. When finished, `core` queues the received inventory in `datastore` so `worker` processes it asynchronously without blocking the response, while the client downloads packages from `public` (Nginx).
2. **Uploading and publishing a package**: When you run `migasfree upload` (or save a deployment in `console`), the request enters through `proxy` to `core`, which stores the binary in shared storage `datashare` and queues a job in Redis. A `worker` picks up the task and hands it to the matching `pms-*` container (for example, `pms-apt` or `pms-yum`), which extracts metadata, regenerates repository indexes, and signs them with the GPG key under `/keys/`. Immediately, `public` serves the newly signed repository.
3. **VPN-less remote support**: Each endpoint’s `migasfree-agent` keeps an outbound WebSocket encrypted with mTLS through `proxy` to the `tunnel` service. When you open an SSH, VNC, or RDP session from the web console, `tunnel` reuses that already-open connection to route the session without opening inbound ports on the user’s network.

### Perimeter and Access Plane

- **`proxy` (HAProxy in global mode)**: serves as the single entry point to the cluster. Docker Swarm runs one replica on every node so an external load balancer or VIP distributes `80/443` traffic across all of them. It handles TLS termination, validates client mTLS certificates, enforces subnet access controls and rate limits, and routes internally over the `infra_network` *overlay* network.
- **`certbot`**: activates when `HTTPSMODE='auto'` to obtain and renew public [Let’s Encrypt](https://letsencrypt.org/) certificates every 12 hours via [Certbot](https://certbot.eff.org/) (validating HTTP-01 challenges through `proxy` and leaving the PEM ready for hot reload).

### Interfaces and APIs Plane

- **`console`**: the web administration interface built as an SPA with [Vue 3](https://vuejs.org/) and [Quasar](https://quasar.dev/) ([migasfree-frontend](https://github.com/migasfree/migasfree-frontend)). It consumes `core`’s REST API to manage computers, attributes, packages, remote actions, and permissions at `https://<FQDN>/`.

- **`core` (:term:\`Core\`)**: the Django engine ([migasfree-backend](https://github.com/migasfree/migasfree-backend)) that holds the data model, evaluates deployments, and exposes the primary REST API (with OpenAPI documentation at `https://<FQDN>/docs/`). Its advanced configuration lives in `/conf/settings.py` inside `datashare`, and after editing it you simply run `sudo migasfree-swarm redeploy core`. Heavy tasks (repositories, inventories) are offloaded to background workers to keep the API responsive.

> **TIP:** For practical Python and Bash examples covering authentication, tokens, and API automation, see Annex. Automating with the REST API.

- **`manager`**: Python service ([FastAPI](https://fastapi.tiangolo.com/) and [Uvicorn](https://uvicorn.dev/)) acting as a load regulator (*backpressure*) during morning sync storms, running the internal certificate authority (CA and mTLS CRLs), orchestrating MGI/MCS builds, and feeding live charts to the `/status` portal over SSE. Its OpenAPI schema is also accessible from `/status`.

### Asynchronous Processing Plane

- **`worker`**: background executors powered by [Celery](https://docs.celeryq.dev/) consuming tasks from Redis: processing hardware/software inventories, precomputing deployments, updating schedules, calculating the alert board, and running database migrations on startup.
- **`beat`**: periodic task *scheduler* that always runs as a **single replica** (*singleton*) to prevent duplicate jobs; it simply enqueues scheduled tasks into Redis for the *workers* to run.

### Persistence and Distribution Plane

- **`database` and `pgpool`**: [PostgreSQL](https://www.postgresql.org/) stores the fleet’s full inventory, attributes, deployments, and audit history. In setups with multiple database replicas, [Pgpool-II](https://www.pgpool.net/) reuses connections (*connection pooling*), shields the engine against traffic spikes, and splits reads and writes toward the configured primary.
- **`datastore`**: a [Redis](https://redis.io/) instance pinned to the *Manager* node acting as an in-RAM “fast scratchpad” for Celery queues, deployment/alert caches, recent `/status` metrics, and `manager`’s admission queue.

- **`datashare`**: shared cluster volume (local on single-node or NFS on multi-node) holding persistent files all nodes must see (accessible via web through [Filebrowser](https://filebrowser.org/) at `/status`):
  - `stack.conf` and `/conf/settings.py` (*stack* and Django configuration).
  - `/ca-certificates/`, `/certificates/`, and `/keys/` (CAs, server TLS, and GPG/RSA keys).
  - `/consoles/`, `/dump/`, and `/plugins/` (auxiliary consoles, backups, and extensions).
  - `/pool/` and `/public/` (MGI images, MCS ISOs, installers, and generated repositories).
  - `/tda/` (precomputed JSON/HTML graphs in `/tda/lenses/`).

- **`public`**: an [Nginx](https://nginx.org/) HTTP server dedicated exclusively to high-speed delivery of signed repositories under `/public/` and MGI/MCS images under `/pool/` with resumable downloads (*HTTP range requests*).

### Cross-Platform, Remote Support, and Intelligence Plane

- **`pms-*`**: format-specific containers isolating each package manager’s dependencies: `pms-apt` (`.deb`), `pms-yum` (`.rpm`), `pms-pacman` (`.pkg.tar.zst`), `pms-apk` (`.apk`), and `pms-wpt` (backed by [windows-package-tool](https://github.com/migasfree/windows-package-tool) and [lshw-windows-emulator](https://github.com/migasfree/lshw-windows-emulator), covered in depth in Chapter 17). Whenever you upload a package or edit a deployment, the corresponding PMS extracts metadata, regenerates repository indexes, and signs them with GPG using `/keys/`.
- **`tunnel`**: an mTLS-authenticated WebSocket *relay* connecting SSH, VNC, or RDP sessions from the console to `migasfree-agent` without opening ports on the client.
- **`tda`**: **Topological Data Analysis** microservice querying the database read-only, grouping machines by similarity with the [Mapper](https://tda-mapper.readthedocs.io/en/main/) algorithm, and storing precomputed 3D maps in `/tda/lenses/` (Chapter 19).
- **`mcp-server`**: [Model Context Protocol](https://modelcontextprotocol.io/) (MCP) gateway connected read-only (`mcp_ro`) for natural-language queries over fleet data, SQL schema, and documentation (MCP Annex).

### Summary (Stack)

In this chapter you saw how the **migasfree v5** *stack* is structured internally into five functional planes—perimeter (`proxy`, `certbot`), interfaces/APIs (`console`, `core`, `manager`), asynchronous queues (`worker`, `beat`), persistence/distribution (`database`, `pgpool`, `datastore`, `datashare`, `public`), and specialized services (`pms-*`, `tunnel`, `tda`, `mcp-server`)—and how they collaborate when syncing machines, publishing packages, or opening remote tunnels.

The full parameter reference for `stack.conf` lives in Server Settings. With the infrastructure understood, in the next chapter you will take the controls of the web administration console.

## B. Modeling

With the server infrastructure deployed and understood, it is time to take the controls. This second block of Part III covers **daily fleet governance**: the web administration console and declarative configuration modeling.

Across five chapters you will learn how to govern the platform from its graphical interface and conceptualize your infrastructure:

- Chapter 11 (Console): the administration web interface, its design with Quasar and Vite, interactive forms, and navigation structure.
- Chapter 12 (Configuration): modeling configuration using **platforms**, **projects**, **formulas**, **attributes**, **singularities**, **faults**, and **domains**.
- Chapter 13 (Devices): fleet governance, endpoints, live hardware inventory, and real-time remote actions.
- Chapter 14 (Release): the package deployment and scheduling engine, software stores, deployments, and package lifecycles.
- Chapter 15 (Master Images): the Golden Image build system (MGI), automated recipes, modular flavours, and mass deployment orchestration.

Upon completing this block, you will master the conceptual framework of systems management with migasfree and be ready to explore the client side.

## Console

> > Design is not just what it looks like and feels like. Design is how it works.
> > — Steve Jobs.

After seeing how the containers of the *stack* collaborate, it is time to move on to the component you will work with every day: [the web administration console](https://github.com/migasfree/migasfree-frontend) (the `console` service), an SPA built with **Vue 3** and **Quasar** that talks to `core` over the REST API and is tuned with monospaced typography and dark mode for long engineering sessions.

In this chapter we are not going to describe every obvious UI button, but rather the **real work patterns** that save time in production: the block structure, the universal search bar, advanced filters with CSV export, **related data**, and context filtering.

### Anatomy and functional blocks

The interface keeps a fixed top bar and a collapsible left sidebar that organizes the entire platform into **five thematic blocks**:

#### The five blocks of the administration sidebar

| Block             | What you manage here                                                                                                    | Reference                                    |
|-------------------|-------------------------------------------------------------------------------------------------------------------------|----------------------------------------------|
| **Configuration** | Platforms, projects, formulas, singularities, tags, attribute sets, faults, user profiles, groups, domains, and scopes. | Chapter 12     |
| **Devices**       | Catalog of manufacturers, models, capabilities, physical/logical printers, and drivers.                                 | Chapter 13      |
| **Release**       | Stores, packages, sets, deployments, schedules, applications, and policies.                                             | Chapter 14        |
| **Master Images** | Configurations, flavors, releases, and MGI builds.                                                                      | Chapter 15 |
| **Data**          | Computer inventory, software diff, history, synchronizations, errors, faults, migrations, and notifications.            | Chapter 19             |

Three utilities stand out in the top bar that you will use constantly:

- **Organization identity**: displays the name defined in `MIGASFREE_ORGANIZATION` (Server Settings) and returns to the Dashboard when clicked.
- **Universal search**: narrows searches instantly across *Computers*, *Attributes*, *Tags*, *Deployments*, *Packages*, *Applications*, or *Devices* (for computers, it searches the fields configured in `MIGASFREE_COMPUTER_SEARCH_FIELDS`).
- **Alert center (bell)**: shows the live count of system notices split by area (server vs. computers) and severity. Clicking any alert jumps straight to the matching filtered list. In Chapter 19 (Data), you will see the **9 default alerts** in detail and how to drive them down to zero every morning.

### Work patterns in the console

Every screen in the console follows the same design patterns so you can work fast without relearning each module:

- **Dashboard**: right after login, it displays summary cards for productive computers, unchecked errors, and pending faults, along with interactive charts by operating system and daily/monthly activity exportable as images.
- **Reactive tables, “More filters”, and CSV export**: let you filter per column or combine lookups by hardware (MAC, UUID, serial number), installed software, and date ranges. The **CSV** export button downloads *all* records matching the active filter (not just the visible page), and **bulk actions** apply tags or mass changes to hundreds of machines at once.

#### Related data and external actions

One of migasfree’s most practical mechanisms is contextual navigation through **related data**. In every listing, key items carry a dropdown menu on the right that queries in real time all resources linked to that record:

1. **Links and counters**: shows at a glance how many attributes, synchronizations, status records, or migrations that object has and jumps to the filtered listing with one click.
2. **Direct external actions**: quick buttons on a computer such as **Events**, simulation, hardware inventory, **PING**, **SSH**, or **VNC**. You can add your own actions via `MIGASFREE_EXTERNAL_ACTIONS` (Server Settings).

#### Detail views and save triad

Large forms are arranged into thematic tabs with hierarchical trees, searchable selectors, and syntax-highlighted code editors for formulas and faults. At the bottom of every form you always have three save buttons designed to keep your momentum: **Save** (returns to the listing), **Save and continue editing** (ideal when testing changes step by step), and **Save and add another** (for creating quick batches of tags or printers).

### Context (Domains and Scopes)

From the user menu in the top bar you can set a Domain (administrative partition by site or branch) or a Scope (personal working filter by classroom or floor). While either is active, tables, the dashboard, and alerts are scoped down to that subset and an **active banner** appears at the top to remind you; simply click its close icon to return to the global view. Detailed configuration is explained in Chapter 12 (Configuration).

> **TIP:** **Trench habit**: before firing a bulk action across dozens of computers, glance at the header to confirm which **Domain** or **Scope** you have active. That one-second check keeps you from pushing changes to the wrong department when jumping between sites.

### Summary (Console)

With these patterns mastered—block menu, universal search, advanced filters with CSV, the **related data** menu, the **save triad**, and the **context** selector—you can navigate the entire web console effortlessly. In the next chapter, we dive into **Configuration** to model how your fleet is classified automatically.

## Configuration

> > Style is a way to say who you are without having to speak.
> > — Rachel Zoe.

After walking through the web console’s layout and navigation in the previous chapter, it is time to take your seat on the bridge: the migasfree **Configuration** module.

A key distinction before starting: in migasfree, the **Configuration** module is not about server internal infrastructure settings (such as network ports, databases, or certificates), but about **the declarative rules with which you decide to classify, govern, and distribute software across your fleet of computers**.

Managing thousands of computers well is not about logging in machine by machine or running blind scripts. It rests on modeling the technical and organizational reality of your institution: knowing what hardware each workstation has, which site or department it belongs to, and what health state it is in. With that data, the server segments your fleet in real time and automatically decides which packages and policies apply to each machine.

In this chapter, you are going to walk through each of these pieces:

- Defining **Platforms and Projects** as the foundations of software delivery.
- Extracting dynamic attributes using **Formulas and Singularities**.
- Manual and automatic classification with **Tag Categories** and **Attribute Sets**.
- Proactively detecting anomalies using **Fault Definitions**.
- Governance and delegation of authority through **User Profiles**, **Groups**, **Domains**, and **Scopes**.

### Overview

The heart of migasfree is **declarative attribute-based management**. Instead of relying on static inventories or fixed IP addresses, each machine periodically evaluates its own state and communicates a collection of identifying attributes (such as architecture, memory, CPU model, department, or subnet) to the server.

From this information, the server unambiguously works out which repositories, packages, peripheral drivers, and policies belong on each machine.

The following diagram summarizes the flow of this synchronization lifecycle:

1. **Synchronization**: The client initiates communication with the server periodically, at system boot, user login, or on demand.
2. **Formulas**: The server responds by sending active applicable formulas—that is, Python or Bash scripts responsible for inspecting the system.
3. **Execution**: The client executes the formula code locally; values emitted to standard output form the machine’s attributes.
4. **Attributes**: The client submits these attributes back to the server, describing hardware, network, and operational context.
5. **Evaluation**: The server evaluates received attributes, resolves logical sets, and determines exactly which software, packages, and configurations match the machine.
6. **Repositories**: The server delivers repository sources, installation/removal actions, and directives the client must execute to converge to the Desired State.

In the **Configuration** module, you define the rules of this loop: which code travels to endpoints, how results get grouped, and what permissions each technician holds. Let’s look at each piece one by one.

### Platforms

Navigation: `Configuration > Platforms`

A **Platform** defines the operating system family running on each computer in the fleet (such as `Linux`, `Windows`, or `Darwin` for macOS).

To ensure consistent and unambiguous naming, migasfree directly uses the value returned by the standard Python function `platform.system()` when executed on the client machine.

In the data model, a platform is defined by a single field:

- **Name**: Platform identifying string.

#### Platform Auto-registration

During synchronization, the client reports its platform to the server. The `MIGASFREE_AUTOREGISTER` setting decides what happens if that platform does not exist yet:

- **Enabled (default)**: the server automatically registers the platform and generates an internal notification with the machine’s IP address.
- **Disabled**: rejects the request with an HTTP 403 error (access denied) and does not issue certificates until an administrator manually creates the platform under **Configuration > Platforms** or registers the machine with authorized credentials.

### Projects

Navigation: `Configuration > Projects`

A **Project** corresponds to a **specific distribution and version** of an operating system (such as *Debian 13 (Trixie)*, *Ubuntu 24.04 (Noble)*, or *Windows 11*), customized, packaged, and maintained by the organization.

It constitutes the **fundamental grouping unit** of the fleet: every computer registered in migasfree belongs strictly to a single project at any given moment, determining its base software channels and native package manager.

> **NOTE:** **The Project Concept: Configuration versus Release**

In the migasfree architecture, the term **Project** serves a key dual role:

1. **Administrative Configuration Namespace (this chapter):** Defines the fundamental identity of the computer (platform, architecture, native package manager, and auto-registration policy).
2. **Packaging and Release Channel** (Chapter 14 (Release)): Serves as the namespace and root container of the repository hierarchy (stores, packages, and deployments). Packages built for a specific project are strictly isolated and only visible and deployable to systems enrolled in that project.

Indeed, the absolute minimum required in `/etc/migasfree.conf` for a client to join the system is configuring **the server FQDN** and **the project** it belongs to. With these two parameters, the client can initiate communication, request mTLS certificates, and begin receiving directives.

#### Project Strategy and Lifecycle

A common mistake when starting with migasfree is creating separate projects for each department, building, or classroom (for instance, `PROJECT-ACCOUNTING` or `PROJECT-ROOM1`). This unnecessarily multiplies technical complexity and the number of repositories to maintain.

The architectural recommendation is to **keep the number of Projects to the bare minimum** (ideally one per base operating system release, such as `debian-13` or `Oracle-linux-10`). You should never split departments, classrooms, or roles into separate projects—handle that dynamically with **Attributes** and **Formulas** instead.

Likewise, project lifecycles must be strictly time-bounded to avoid spreading resources too thin. For example, in the real-world experience of AZLinux, only the last two major versions are kept active (such as `AZLinux-24`, based on Debian 12, and `AZLinux-26`, based on Debian 13). Previous versions (such as `AZLinux-12` or `AZLinux-16`, based on earlier Ubuntu versions) reached their End of Life (EOL) and stopped receiving packaging and maintenance, focusing all technical effort solely on production versions.

#### Key Fields

Besides a descriptive name without spaces (for example, `AZLinux-24`), each project sets four structural parameters: **Platform** (`Linux`, `Windows`…), **Package Management System** (`APT`, `DNF`, `WPT`…), **Architecture** (`amd64`, `arm64`, `x86_64`…), and **Auto register computers**, which controls whether new endpoints are automatically added to the database on sync without prior administrator action.

#### Creation from Templates

Besides manual field-by-field creation, the migasfree web console provides an **Add from Template** button in the action bar. This feature dramatically speeds up initial setup by connecting your server to the [project-templates](https://github.com/migasfree/project-templates) catalog.

Administrators can import templates from two origins:

- **Remote Catalog**: Official public GitHub repository managed by the migasfree community, offering production-ready templates for Debian, Ubuntu, Rocky Linux, Alpine, and Windows.
- **Local Catalog**: Private corporate or experimental templates stored locally in `/templates/` within shared storage.

Selecting a template and naming the project automatically triggers the server to:

1. Create the **Project** with its platform, package manager, and architecture pre-configured.
2. Generate the associated **MGI Configuration** (partition schemes, base scripts, and modular flavours).
3. Imports the pre-configured software architecture: **stores**, **packages**, **deployments**, and ready-to-use **applications**.

This allows deploying a robust, functional software distribution in seconds.

#### Physical Structure on the Server

When you create a project, the backend automatically sets up the directory tree on disk to store its repositories and package stores, making them publicly reachable at `https://<FQDN>/public/`.

If a project is deleted from the console, the server removes its database metadata while preserving physical packages in shared storage to prevent accidental data loss.

#### Migration Traceability

When a workstation upgrades its base operating system (for example, upgrading from `AZLinux-22` to `AZLinux-24`), the client reports the new project upon its next synchronization.

The server detects the project change, updates the computer record, and automatically generates an entry in the **Migrations** history table (accessible from the **Data > Migrations** menu). This allows auditing the timeline and adoption rate of new operating system versions across the organization with chronological precision.

### Formulas

Navigation: `Configuration > Formulas`

In migasfree, a Formula is the script that dynamically extracts a specific characteristic from workstations, their network environment, or logged-in users. It is the main building block you will rely on to segment your fleet and drive software distribution.

As a migasfree administrator, one of your primary strategic tasks will be designing and maintaining the formulas that define the technological and organizational DNA of your fleet.

Technically, a formula takes the form of an executable code snippet (script in any supported interpreter, such as Bash, Python, or PowerShell) that the server sends to clients during synchronization. The migasfree client executes this code locally on the workstation. With the resulting value, an **Attribute** associated with the computer is generated.

> **NOTE:** A **formula** is the *extraction rule*; the **attribute** is the *extracted runtime value*.

#### Definition and Output Classes

Each formula combines its three-character **Prefix** (`HST`, `NET`, `RAM`, `CPU`, `PCI`…), its **Enabled** toggle, the **Language** (`bash`, `python`, `perl`, `php`, `ruby`, `cmd`, or `powershell`), the **Code** executed with administrator privileges on the client, and the output **Kind** that determines how the server parses the result:

> 1. **Normal**: Standard output produces a single value (or single line).
>    Optionally, it can include a human-readable description separated by a tilde character (`<value>~<description>`). The text before the tilde is the attribute’s technical identifier, while the text after it provides readable context in the web console.
>    *Python Example (formula MACHINE NAME, prefix HST)*:

```python
   import platform
   print(platform.node())
   ```

>    If the computer network hostname is `pc-despacho-01`, the server will register the attribute as `HST-pc-despacho-01`.
> 2. **List**: The script returns multiple comma-separated values, where each element can incorporate its own description (`<value>~<description>, ...`). The server will create an independent attribute for each element in the list.
>    An example of this type of formula can be found in the default `PCI Devices` formula. You can run its code on a client computer to verify its format, obtaining output similar to this:

```text
   8086:a706~Host bridge: Intel Corporation Device a706 ,
   8086:a70d~PCI bridge: Intel Corporation Device a70d ,
   8086:a7a0~VGA compatible controller: Intel Corporation Device a7a0 (rev 04) ,
   8086:a71d~Signal processing controller: Intel Corporation Device a71d ,
   8086:a74d~PCI bridge: Intel Corporation Device a74d ,
   8086:a73d~PCI bridge: Intel Corporation Device a73d ,
   8086:a76e~PCI bridge: Intel Corporation Device a76e ,
   10de:28a0~VGA compatible controller: NVIDIA Corporation Device 28a0 (rev a1)
   ...
   ```

>    As you can see, the output is a comma-separated list of values. Each value is a string containing the technical identifier of the component and a human description separated by a tilde (`~`). The server will create an independent attribute for each element in the list.
> 3. **Add Right**: Designed to model contextual hierarchies using the **dot character (`.`)** as a level delimiter (as in LDAP directory trees or geographical locations). From a string with dot-separated levels (for example, `PLANTA-1.SEDE-CENTRAL.ZARAGOZA`), the server breaks down the string and automatically generates the cumulative series of attributes:
>    * `UBI-ZARAGOZA`
>    * `UBI-SEDE-CENTRAL.ZARAGOZA`
>    * `UBI-PLANTA-1.SEDE-CENTRAL.ZARAGOZA`
>    This allows targeting a deployment to the entire city, to the entire site, or to a specific floor using a single formula.
> 4. **Add Left**: Operates analogously, also using the **dot character (`.`)** as a delimiter, but building the hierarchy in the reverse direction (from root to branches): an output `A.B.C` generates attributes `A`, `A.B`, and `A.B.C`.
> 5. **JSON**: Allows emitting data structures in JSON format, either as a single dictionary object or as a list of objects with the keys `value` (technical value) and `description` (optional description).

```python
   import json

   # Hardcoded example to illustrate the expected format
   interfaces = [
       {"value": "192.168.1.50", "description": "Ethernet Cableado"},
       {"value": "10.0.5.20", "description": "Wi-Fi Corporativo"}
   ]
   print(json.dumps(interfaces))
   ```

>    The server will process the JSON and register two independent attributes: `NET-192.168.1.50` (with description “Wired Ethernet”) and `NET-10.0.5.20` (with description “Wi-Fi Corporativo”).
> **WARNING:** **Test your formulas before enabling them**: every formula runs as `root` on every synchronization across all your machines. A slow script stalls the client on every boot, and one that prints timestamps or volatile values will flood the database with hundreds of junk attributes in a matter of hours.

#### Common Production Examples

In production, formulas solve two everyday needs for you:

1. **Segment the fleet**: Deliver software, policies, and settings based on each workstation’s traits (hardware, network topology, or user identity).
2. **Real-time diagnostics and querying**: Obtain dynamic system state information (disk space, firmware versions, security parameters, etc.) to facilitate advanced searches, audits, or filtering in the web console, even without associating any deployment with them.

Among the most common use cases we find:

- **Hardware**: Formulas such as `RAM` (total physical memory), `CPU` (architecture and cores), or `GPU` (graphics card). They allow, for example, deploying heavy applications or specific drivers only to machines with the appropriate hardware.
- **Network and Topology**: Formulas such as `IP` (assigned address), `NET` (departmental subnet), or `GW` (corporate gateway).
- **Identity and Directory**: Formulas such as `GRP` (user Active Directory / OpenLDAP security groups) or `OU` (organizational unit processed with class `R`).

#### Basic System Formulas

Unlike standard formulas (which are sent to workstations and executed by the migasfree client), basic formulas do not run code on the client: **they are calculated and managed internally by the migasfree server** during synchronization:

- CID: Assigns the unique and permanent numerical identifier of each computer, corresponding to the `id` field of its database record (for example, `CID-1042`). Unlike the MAC address or motherboard UUID (which may change when components are replaced), the `CID` remains immutable throughout the machine’s lifespan and is the primary reference printed by `migasfree-label` on the computer.
- **SET**: From the attributes reported by the client, the server automatically computes which sets the machine belongs to and assigns the matching `SET` attributes. Every computer belongs to the special `SET-ALL SYSTEMS` set, which is especially handy for rolling out software fleet-wide or applying final calendar delays.

### Singularities

Navigation: `Configuration > Singularities`

Exceptions always show up in heterogeneous fleets: machines on special distributions, interactive kiosks, or mixed architectures where a formula’s standard code fails, needs a different approach, or has to adapt to a specific scenario.

A Singularity is an **exception to a formula**: it lets you run alternative **Code** (even in a different **Language**) only when the machine matches the **Included attributes** and does not have the **Excluded attributes**.

For example, imagine a `DEP` formula in Python that extracts the department from the standard hostname of your computers (`pc-accounting-04` → `ACCOUNTING`):

```python
import platform
parts = platform.node().split("-")
print(parts[1].upper() if len(parts) > 1 else "GENERAL")
```

If classroom machines follow another naming convention (`room03-pc12`), instead of cluttering the general formula with special cases, you create a Python singularity for `SET-CLASSROOMS` with priority `10`:

```python
import platform
print(platform.node().split("-")[0].upper())
```

When a machine matches several enabled singularities for the same formula, the server selects and sends to the client only the one with the **highest numeric priority** (for example, `20` takes precedence over `10`); if none match, it sends the base formula code. It is good practice to assign priorities leaving gaps (`10`, `20`, `30`…) and reserve the highest numbers for the most specific exceptions, so you can insert new rules without renumbering existing ones.

> **NOTE:** In **Singularities**, the **highest** number wins—the exact opposite of **Policy** groups (Chapter 14), where the lowest number is evaluated first.

### Tag Categories

Navigation: `Configuration > Tag Categories`

A Tag Category groups manual tags under a common three-letter prefix (such as `UBI`, `DEP`, or `ROL`), keeping the inventory organized.

In turn, a **Tag** is an attribute you assign manually to a computer (for example, `DEP-CONTABILIDAD` or `UBI-PLANTA-1`). Unlike formulas, a tag **does not run any script on the client**: you simply assign it from the web console or via `migasfree tags` on the machine itself, and from then on it works just like any other attribute to segment the fleet and deploy software.

To create a category, only three parameters are needed beyond its name and active toggle: the three-character **Prefix** (`UBI`, `DEP`, `ROL`) and the aggregation **Kind** (Normal, List, Add Right, or Add Left—identical to formulas).

#### Management with the migasfree tags Command

The migasfree client provides the `migasfree tags` subcommand to query, assign, and communicate tags directly from the workstation console:

```text
usage: migasfree tags [-h] (-g | -s [TAG ...] | -c [TAG ...])

options:
  -h, --help            show this help message and exit
  -g, --get             Obtener etiquetas del servidor (formato JSON)
  -s, --set [TAG ...]   Establecer etiquetas en el servidor
  -c, --communicate [TAG ...]
                        Comunicar etiquetas al servidor
```

Through its options we can perform standard tagging operations on the machine:

- **Query tags**: Displays currently assigned tags to the computer on the server in JSON format (for example, `migasfree tags -g`).
- **Set and sync**: Assigns one or more tags to the computer on the server (for example, `migasfree tags -s "UBI-PLANTA-2" "DEP-CONTABILIDAD"`) and automatically triggers synchronization to apply changes and deploy corresponding packages.
- **Communicate without sync**: Registers tags on the server without triggering immediate software installation (for example, `migasfree tags -c "UBI-ALMACEN"`), very useful during prior staging and provisioning.

### Attribute Sets

Navigation: `Configuration > Attribute Sets`

An **Attribute Set** is a logical grouping built on set algebra (attribute inclusion and exclusion) that the server evaluates on every synchronization.

When a computer synchronizes and its attributes satisfy the defined conditions, the server automatically assigns it an attribute with the `SET` prefix (for example, `SET-EQUIPOS-POTENTES`).

#### When to use Attribute Sets vs. Tags?

Although both tags and attribute sets allow segmenting the fleet, their nature and maintenance are very different:

- **Tags (manual and static)**: Require direct administrative intervention to be assigned to each computer (from the web console or with `migasfree tags`). They are ideal for subjective or organizational classifications that no script can deduce (such as `DEP-MARKETING` or `ROL-RECEPCION`). Their main drawback is that they do not update automatically if workstation characteristics change.
- **Attribute Sets (automatic and dynamic)**: The server calculates computer membership in real time according to reported attributes. If a computer’s RAM is upgraded or it is moved to another subnet, it will immediately belong to (or cease to belong to) the set without human intervention.

Therefore, whenever grouping criteria can be inferred from technical attributes (hardware, network, user, or software), an attribute set is preferable for its scalability and unattended maintenance.

An enabled set is defined by two logical lists—**Included attributes** and **Excluded attributes**—plus optional **Geographic coordinates** (latitude and longitude) to place sites or sets on inventory maps.

> **IMPORTANT:** **Boolean logic (`OR`, `NOT`, and how to compose `AND`)**

Across **Attribute Sets**, **Singularities**, **Deployments**, **Domains**, and **Policies**, both attribute fields always follow the exact same rule:

- **Included attributes acts as a union (`OR`)**: if you add multiple attributes, matching *any* of them is enough for a computer to be included (for example, adding `CID-3578` and `CID-3579` includes both machines—it does not require one machine to be both at once).
- **Excluded attributes acts as a negation (`NOT`)**: if the workstation has *any* of the excluded attributes, it is left out even if it matches the inclusion list.
- **How do you require an intersection (`AND`)?**: when you need to target only machines that meet two conditions at once, there is no “and” field, but you can achieve it with two sets. Example: you want the machines that are **laptops** (attribute `PORTATIL`) **and** also belong to **Accounting** (attribute `DEP-CONTABILIDAD`).
  1. Create a set called `NO-PORTATILES`: it includes `SET-ALL SYSTEMS` (every machine) and excludes `PORTATIL`. Result: every machine that is **not** a laptop.
  2. Create a second set, `PORTATILES-CONTABILIDAD`: it includes `DEP-CONTABILIDAD` and excludes `SET-NO-PORTATILES`. Result: the Accounting machines, minus those that are not laptops; that is, only the **Accounting laptops**.

  In short: “Accounting, removing the ones that are not laptops”. Since migasfree computes first the sets that other sets depend on (see below), you do not need to worry about the order.

#### Nested Sets and Loop Protection

An attribute set can include or exclude attributes generated by *other* attribute sets (`SET-*` attributes), much like nested groups in Active Directory.

To avoid conflicts when evaluating them, migasfree automatically handles the evaluation order:

1. It checks which sets depend on others and computes base sets first before those that depend on them.
2. It immediately checks that you haven’t created an infinite loop: if you try to make set *A* include *B* and *B* include *A*, the console blocks saving and warns you which sets conflict with each other.

#### Practical Example: Dynamic Classroom Grouping

Imagine that you need to manage the software of a teaching classroom (for example, `AULA-3`) composed of specific workstations (`CID-3578` to `CID-3585`), ensuring that a duty teacher’s computer in that same room is excluded from training installations.

1. **Creation of the set**: We create the set `SET-AULA-3`.
2. **Included attributes**: We assign the list of identifiers `CID-3578`, `CID-3579`, …, `CID-3585` (or a common tag or subnet like `NET-192.168.30.0/24`).
3. **Excluded attributes**: We add the identifier of the duty workstation `CID-3590`.

Any deployment targeting `SET-AULA-3` will automatically reach all students in the classroom. If one afternoon urgent tools like GIMP or Inkscape are required for a workshop, simply add the packages to the deployment linked to `SET-AULA-3`: as soon as the computers log in, the software will install unattendedly without having to physically visit the classroom or touch machines one by one.

### Fault Definitions

Navigation: `Configuration > Fault Definitions`

Instead of waiting for a user to call because something stopped working, it pays to get ahead of the problem. **Fault Definitions** let you move from firefighting to catching issues before they interrupt anyone’s work.

A fault definition is a diagnostic script shipped to clients to watch services, storage health, certificates, or critical peripherals before an outage happens.

Beyond its name, operational description (useful for noting the recommended fix), **Enabled** state, **Language**, and **Code**, a fault definition has two key scoping fields:

- **Included and excluded attributes**: delimit where the script runs (for example, include `PLT-Linux` if the code uses Bash utilities so it does not fail on Windows clients).
- **User profiles**: technicians or operators who will see the alert on their dashboard (if left empty, all administrators receive it).

#### Execution Mechanics and Alert Lifecycle

A fault works through a simple, reliable pattern:

1. The client runs the code during its periodic synchronization.
2. If the system is working properly, the script **produces no output** and exits with exit code 0.
3. If the script detects an anomaly, it prints a clear failure description, the measured value, and—to save you time later—recommended remediation steps to standard output.
4. The client sends this output to the server, which automatically creates a **Fault** record linked to the computer (accessible from **Data > Faults**).
5. The web console alert counter increments in real time, showing the incident to assigned technicians for immediate resolution. Once the cause is resolved, the technician can mark the fault as checked.

##### Practical Example: Critical Disk Space Detection in /var

The following Python script checks whether the `/var` partition exceeds 90% usage and indicates both the anomaly and recommended action:

```python
import shutil

total, used, free = shutil.disk_usage('/var')
percent_used = (used / total) * 100

if percent_used > 90:
    free_mb = free // (1024 * 1024)
    print(
        f"Espacio critico en /var: {percent_used:.1f}% ocupado ({free_mb} MB libres). "
        "Accion: ejecute 'apt clean' o revise ficheros de registro en /var/log."
    )
```

> **TIP:** **Watch your disks before Monday morning**: a ten-line check like this catches a `/var` partition filling up with caches or runaway logs before a user calls on Monday morning because their graphical session will not start.

### User Profiles

Navigation: `Configuration > User Profiles`

In migasfree it is important to distinguish between **computer users** (end users logging into workstations) and **administrative users** (administrators, support technicians, packagers, or auditors) who manage the platform itself.

This section configures the accounts of the latter, defining their identity, access credentials for the web console and REST API, operational privileges (channeled through groups), and the set of organizational domains over which they have authority.

> **NOTE:** **Secure provisioning:** The initial root account generated during server deployment is intended exclusively for initial installation tasks. It should never be shared among the IT team. The superadministrator should use this section (*Configuration > User Profiles*) to create named, individual accounts for each technician, applying the principle of least privilege through specific group and domain assignments.

Each administrative profile brings together identity and access control in a compact set of options:

| Parameter                      | Operational Role                                                                                                            |
|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| **Identity and access**        | `Username`, email, and full name, together with **Staff** (console access) and **Superuser** (unrestricted global control). |
| **Token**                      | Auto-generated key to authenticate REST API calls from scripts and CI/CD pipelines.                                         |
| **Enabled**                    | Activates or deactivates the account; uncheck it instead of deleting the record to preserve historical audit trails.        |
| **Groups and Permissions**     | Inherited roles (`Domain Admin`, `Configurator`, `Packager`…) plus any additional individual permissions.                   |
| **Domains, Domain, and Scope** | Organizational boundaries authorized for the user and active context selected in the web session.                           |

### Groups

Navigation: `Configuration > Groups`

**Groups** allow organizing administrative user privileges according to the principle of least privilege, assigning each functional profile only the permissions necessary for their duties.

Upon initializing the database, migasfree creates a set of default groups modeling common roles in an IT team:

| Group                | Key Responsibilities and Permissions                                                                                                                                                |
|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Domain Admin**     | Domain administrator. Can manage computers, create deployments, and define scopes exclusively within their assigned domains. Cannot modify global formulas or base system packages. |
| **Configurator**     | Configuration administrator. Can create and edit projects, platforms, formulas, singularities, tag categories, and fault definitions.                                               |
| **Liberator**        | Release manager. Manages release policies, deployment schedules, and package assignments to computers.                                                                              |
| **Packager**         | Software manager. Authorized to upload packages to stores, build packages, and manage application categories.                                                                       |
| **Computer Checker** | Support technician. Audits synchronizations, inspects faults, and monitors computer telemetry without modification permissions on deployments.                                      |
| **Device Installer** | Hardware operator. Registers and assigns physical devices and printers to attributes or computers.                                                                                  |
| **Reader**           | Read-only profile. Allows querying tables, dashboards, and inventories without permission to modify configurations.                                                                 |

#### Role Composition and Custom Groups

A user can belong to several groups at once, combining their permissions (for example, assigning `Reader` + `Packager` to a packager, or `Domain Admin` + `Liberator` to a site lead). That modularity saves you from handing out global superuser privileges for everyday work.

You can also create **custom groups** tailored to your organization’s structure at any time, picking fine-grained permissions for each migasfree resource.

### Domains

Navigation: `Configuration > Domains`

A **Domain** represents an independent organizational or territorial demarcation (for example, a ministry department, university faculty, or provincial delegation). It allows delegating fleet management to local technicians while ensuring they can only view and manage machines under their responsibility.

Each domain (`SEDE-CENTRAL`, `CAMPUS-NORTE`…) is configured using **Included and excluded attributes** (automatic membership rules), **Available tags** (the only tags its technicians can assign via `migasfree tags`), and **Domain administrators** (users granted delegation over that boundary).

#### Mechanics and Delegated Authority

The operation of a domain follows a strict segmentation and security flow:

1. **Automatic membership**: The server evaluates included and excluded attribute rules during each synchronization, automatically assigning the attribute `DMN-<NOMBRE_DOMINIO>` to the corresponding computers.
2. **Visual isolation**: When a domain administrator logs in and selects their domain, the web console filters all listings, dashboards, and alerts: they will only see computers, deployments, and data from their site, keeping the rest of the organization completely invisible.
3. **Operational boundaries**: The *Domain Admin* role allows creating local deployments (using packages already present in the corporate catalog) and registering local peripherals, but prevents uploading new packages to the server or modifying base configuration (formulas, tag categories, singularities, or faults).

> **NOTE:** **Deployment policy coordination**: It is essential to coordinate global directives with local ones. If the superadministrator defines a policy to mandatorily uninstall software across the entire fleet and a domain administrator schedules its mandatory installation in their site, machines will enter a continuous loop of successive installation and uninstallation on each synchronization.

### Scopes

Navigation: `Configuration > Scopes`

A **Scope** is a personalized subset of computers defined within a specific domain. It functions as a dynamic work filter allowing each technician to narrow down their working area temporarily or permanently (for example, “Physics Lab”, “VIP Computers”, or “Floor 3 Workstations”).

Unlike domains (which are corporate in reach and define global system security), scopes are **strictly personal**: each operator freely creates their own filters according to convenience, being visible and accessible solely by their creator without interfering with the rest of the team’s work. Any user with access to the web console can create as many scopes as needed, without requiring superuser privileges.

Each scope (for example, `AULA-101` or `SERVIDORES-PRUEBAS`) is tied to an owning **User** and a **Domain**, filtering its computers via **Included and excluded attributes**.

#### Filter Activation and Scope

When you activate a scope from the selector in the navigation bar (as you saw in Chapter 11 (Console)), the entire interface—inventories, queries, dashboards, and alerts—stays scoped to those computers under the top notice bar until you turn it off.

### Summary (Configuration)

With Platforms, Projects, Formulas, Singularities, Tags, Attribute Sets, and Faults you now have the full model for your fleet to classify itself and alert you before an issue grows, without losing permission boundaries thanks to Domains and Scopes.

With classification rules in place, in Chapter 13 (Devices) you will bring order to a classic source of support tickets: your printer fleet.

## Devices

> Any sufficiently advanced technology is indistinguishable from magic.
> — Arthur C. Clarke.

With classification and segmentation rules mastered in the previous chapter, we now apply that same logic to the physical hardware connected to your workstations. In any medium-to-large organization, managing the **printer** fleet is one of the most frequent sources of support tickets and wasted time: hundreds of heterogeneous models, specific drivers, varied network protocols, and constant workstation moves or hardware failures.

Although you will see this module in the console under the generic name **Devices** (designed to support other peripherals in the future), **in practice today it is used exclusively to inventory, configure, and deploy printers**.

The traditional approach—installing drivers machine by machine, manually configuring IP addresses, resolving manufacturer driver dependencies, and repeatedly attending helpdesk calls for paper trays or duplex settings—is costly, error-prone, and unscalable.

True to its philosophy, migasfree resolves this challenge through **abstraction and declarative management**:

- **Centralized Inventory**: Provides an exact record of which physical printers exist in the organization, their serial numbers, IP addresses, models, and locations.
- **Declarative assignment**: You do not install printers by hand on every machine; instead, you bind them to **attributes** (for example, to an entire classroom via `AUL-AULA-01`, to a site via `UBI-CENTRAL`, or to a single computer via its `CID`).
- **Unattended Deployment**: During synchronization (`migasfree sync`), the server tells the client which printers should be configured; the client itself installs the drivers, configures the printing subsystem (such as CUPS on Linux or the Windows print spooler), and purges obsolete queues.
- **End-User Self-Service**: Through the `migasfree-play` catalog, users can install available office or floor printers with a single click without administrative privileges.
- **Transparent Hardware Replacement**: If a printer fails and is replaced by a different model, an atomic device swap in the console automatically reconfigures all workstations upon their next sync.

In this chapter, you will walk through the options in this module following the logical modeling order:

- **Manufacturers**: Registry of commercial printer brands.
- **Device Types**: Conceptual classification of peripherals.
- **Connections**: Definition of communication protocols and interface parameters (USB, TCP/Raw, LPD, Serial, Parallel).
- **Features**: Functional printing profiles and capabilities (Duplex, Black & White, Color, Envelopes).
- **Models**: Catalog of hardware models, PPD drivers, and support packages.
- **Devices**: Physical inventory of printers, network parameters, and queue mappings.
- **Device Replacement**: Atomic printer swap mechanism.
- **Logical Devices**: Global view and auditing of print queues.
- **Drivers**: Global catalog of PPD files and required driver software packages.

### Overview (Devices)

To eliminate the nightmare of manual printer management, migasfree structures device governance into five sequential stages:

The workflow follows these five stages:

1. **Hardware Catalog Definition**: Register **Manufacturers** (e.g., *HP*, *Epson*, *Kyocera*) and functional **Features** (*B&W*, *Color*, *Envelopes*).
2. **Models and Drivers Definition**: Register the **Model** (*AL-M300*), specify its interfaces (*TCP*, *USB*), and map PPD drivers and required packages per feature.
3. **Physical Printer Registration (Device)**: Create the **Device** record (*Printer-Finance-01*), select its model and connection, and enter its IP or USB port.
4. **Logical Mapping to Attributes**: In the device form, create **Logical Devices** mapping specific features to organizational attributes (*DEP_FINANCE*).
5. **Automatic Client Provisioning**: During each sync, clients install driver packages and configure local CUPS queues automatically.

Let’s go through each menu section step by step.

### Manufacturers

Navigation: `Devices > Manufacturers`

A **Manufacturer** represents the hardware brand (`HP`, `Brother`, `Epson`, `Canon`, `Kyocera`, `Ricoh`, `Zebra`…) and only requires a unique name as the first classification tier in the catalog.

### Types

Navigation: `Devices > Device Types`

Although the data model is extensible, in current migasfree operations the only active device type is `PRINTER` (responsible for interacting with CUPS on Linux and the Windows print spooler).

### Connections

Navigation: `Devices > Connections`

A **Connection** defines the communication protocol or physical interface used to reach the peripheral.

migasfree includes **five default connection types** out of the box:

- **USB**: Direct local USB connection. Requires the `URI` parameter (e.g., `usb://EPSON/AL-M300`).
- **LPT**: Traditional parallel port connection. Requires the device node path (e.g., `/dev/lp0`).
- **TCP**: Direct raw TCP socket network connection (default port 9100 / AppSocket). Requires the `IP` parameter.
- **LPD**: Line Printer Daemon network protocol. Requires `IP` and remote queue `NAME`.
- **SRL**: Serial port connection. Requires device path (`/dev/ttyS0`) and baud rate parameters.

Each definition pairs its name and device type with a comma-separated **Fields** list acting as a form template; the values entered for each printer are stored as JSON in its `data` field:

```json
{
  "IP": "192.168.1.150",
  "PORT": "9100",
  "LOCATION": "Planta 1 - Secretaría",
  "NAME": "HP LaserJet en Secretaría Central"
}
```

### Features (Devices)

Navigation: `Devices > Features`

A **Feature** is a **preconfigured print profile** for a printer (for example, black-and-white duplex, color, or envelope tray).

Its main purpose is to save end users clicks and save you support calls: instead of forcing everyone to hunt through advanced options (resolution, paper trays, or duplex printing) every time they print a document, you publish queues that come pre-tuned out of the box for each use case.

For example, a single physical multifunction printer can expose multiple dedicated features:

- **BN / DRAFT**: Standard black-and-white printing, economic toner consumption, single-sided.
- **COLOR**: High-resolution color printing on photo paper.
- **MULTIPURPOSE**: Printing routed specifically to the manual feed tray (envelopes, certificates, cardstock).

By decoupling features (you only need a name such as `Printer (cups)`, `BW`, `COLOR`, `DUPLEX`, or `MULTIPURPOSE`), migasfree lets you publish **multiple logical print queues for the same physical device**, assigning each one to different departments according to their needs and cost-saving policies.

### Models

Navigation: `Devices > Models`

A **Model** defines a specific commercial product manufactured by a vendor (e.g., `LaserJet Pro M404n`, `AL-M300`).

The model acts as the meeting point between physical hardware, supported communication interfaces, and the drivers required for each operating system and feature:

| Block and Parameter   | Role in the Model                                                                                                                                                                                                                        |
|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **General**           | Links **Type** (`Printer`), **Manufacturer**, supported **Connections** (`Socket (JetDirect)`, `IPP`, `USB`…), and commercial **Name** (spaces are automatically converted into underscores).                                            |
| **Drivers**           | Maps each **Project** (`AZLinux-24`, `Debian-12`…) and **Feature** (`BN`, `COLOR`, `DUPLEX`…) to the absolute `.ppd` file path on Linux or the Windows driver name, along with **Packages to install** (`acme-epson-al-m300`, `hplip`…). |

#### PPD Files and Driver Preparation

A **PPD** (*PostScript Printer Description*) file describes in full detail the capabilities, resolutions, tray options, and print modes supported by a printer.

Such files can be obtained directly from the manufacturer or through specialized open-source repositories such as [OpenPrinting](https://www.openprinting.org/printers).

Procedure to create custom PPD files with default options pre-set:

1. **Obtain the Base PPD**: Download the original PPD file from the vendor driver or OpenPrinting database.
2. **Install Printer Locally on Test Machine**: Configure the printer locally in CUPS.
3. **Adjust Graphical Options**: Set default options (paper tray, duplex, economy mode) via the CUPS web interface (`http://localhost:631`).
4. **Extract Modified PPD**: Retrieve the generated PPD file from `/etc/cups/ppd/<queue_name>.ppd`.
5. **Package and Upload to Server**: Package the PPD files into a custom `.deb` or `.rpm` package and upload it to the migasfree server.

### Devices (#2)

Navigation: `Devices > Devices`

A **Device** represents a concrete, individual physical unit installed in the organization (with its unique IP address, serial number, or USB port).

Each device is configured in two blocks on its registration form:

| Block and Parameter   | Operational Role                                                                                                                                                                                                                                    |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **General**           | Defines the unique **Name** (e.g., `PRN-ZAR-0102`), **Attributes** to publish it in `migasfree-play`, the **Model**, the chosen **Connection**, and dynamic network/location fields (`IP`, `LOCATION`, `PORT`, `NAME`).                             |
| **Logical Devices**   | Creates the associated queues by selecting **Feature**, an optional **Alternative name** (spaces become underscores, e.g., `Secretary_Printer`), and target **Attributes** (`DEP-SECRETARIA`, `AUL-AULA-3`, `CID-1`…) that will receive it on sync. |

> **TIP:** The fastest way to register a device is filling in its name, model, connection parameters, and adding logical queues directly in the device form.

#### Client Provisioning

During periodic synchronization (or when running `migasfree-client` on demand):

1. The server evaluates the computer’s attributes and collects all assigned logical print queues.
2. It resolves the required hardware model, connection parameters, and PPD driver paths.
3. The migasfree client processes this payload, automatically installs required driver packages, and configures CUPS queues.
4. If a computer no longer matches target attributes (for instance, if moved to another department), the client automatically removes obsolete queues.

### Replacement

Navigation: `Devices > Device Replacement`

In peripheral lifecycle management, hardware failures and model upgrades are inevitable.

Imagine a busy network printer shared by 200 users fails and must be replaced by a different model from a different vendor.

With migasfree, all you have to do is run a **Device Replacement** specifying the old device and the new one. Just that.

> **TIP:** **The classic Monday in administration**: when a department printer serving twenty-five desks dies, you do not have to walk desk to desk swapping drivers and queues. You add the new printer to the catalog, run a **Replacement**, and forget about it: on the next sync, every machine points to the new printer.

#### Replacement Mechanics

1. The administrator registers the new physical printer in the catalog.
2. Navigates to **Device Replacement**, selects the old printer and the new destination printer.
3. Upon confirmation, migasfree automatically reassigns all logical print queues, connection mappings, and attribute rules to the new hardware.

On the next workstation sync, migasfree clients detect the updated device parameters and redirect the print queues without end users having to touch a thing.

### Logical Devices and Drivers (Global Views)

Navigation: `Devices > Logical Devices / Devices > Drivers`

Although both print queues and drivers are normally created inside the **Devices** and **Models** forms, these two cross-cutting views let you audit the entire catalog from one place:

- **Logical Devices**: gathers every queue (Logical Device) delivered to end users by combining physical printer, feature (or underscore-sanitized alternative name), and deployment attributes.
- **Drivers**: consolidates which PPD file (Linux) or exact driver name (Windows) and which packages correspond to each model and project, making quick audits and mass *driver* updates straightforward.

### Hands-on Practice (Devices)

To put everything you just saw into practice, you are going to follow a complete hands-on case: registering the **EPSON AL-M300** model and installing two physical printers (one networked over TCP and one local over USB) with three distinct capabilities:

- **BN**: Standard black-and-white printing.
- **MP**: Multipurpose tray printing (envelopes/labels).
- **DUPLEX**: Mandatory double-sided printing.

#### 1. Preparing the Corporate PPD Package

Download the `fun-with-migasfree-examples` project containing sample driver files.

```bash
sudo apt-get install unzip wget
wget https://github.com/migasfree/fun-with-migasfree-examples/archive/master.zip
unzip master.zip
cd fun-with-migasfree-examples-master/acme-epson-al-m300

# Paquetes necesarios para la construcción
sudo apt update
sudo apt install devscripts build-essential debhelper dh-make
```

In the book examples repository, open the `acme-epson-al-m300` directory containing the sample PPDs.

```bash
ls usr/share/ppd/acme
```

```text
Epson_AL_M300-ps-es.ppd
Epson_AL_M300-MP-ps-es.ppd
Epson_AL_M300-duplex-ps-es.ppd
```

Build the corporate package and upload it to the migasfree server:

```bash
/usr/bin/debuild --no-tgz-check -us -uc
sudo migasfree upload -f ../acme-epson-al-m300_1.0_all.deb
```

Next, under **Release > Deployments** (a module we will examine in detail in Chapter 14 (Release)), we create a deployment to distribute the printer packages with the following parameters:

- **Name**: `Printers`
- **Project**: The one matching our workstations (for example, `FWM`).
- **Included Attributes**: `All Systems`
- **Origin**: `Internal`
- **Available Packages**: `acme-epson-al-m300`

#### 2. Creating Manufacturer and Features

- **Devices > Manufacturers**: Add manufacturer `EPSON`.
- **Devices > Features**: Create features `BN`, `MP`, and `DUPLEX`.

#### 3. Defining Model and Drivers

Under **Devices > Models**, create the model with the following parameters:

- **Type**: `PRINTER`
- **Manufacturer**: `EPSON`
- **Connections**: Select `USB` and `TCP`.
- **Name**: `AL-M300`

Click **Save and continue editing**, and in the **Drivers** block associate the three lines corresponding to our project (for example `FWM`):

- **Driver 1**:
  - *Project*: Matching project
  - *Feature*: `BN`
  - *Name*: `/usr/share/ppd/acme/Epson_AL_M300-ps-es.ppd`
  - *Packages to install*: `acme-epson-al-m300`
- **Driver 2**:
  - *Project*: Matching project
  - *Feature*: `MP`
  - *Name*: `/usr/share/ppd/acme/Epson_AL_M300-MP-ps-es.ppd`
  - *Packages to install*: `acme-epson-al-m300`
- **Driver 3**:
  - *Project*: Matching project
  - *Feature*: `DUPLEX`
  - *Name*: `/usr/share/ppd/acme/Epson_AL_M300-duplex-ps-es.ppd`
  - *Packages to install*: `acme-epson-al-m300`

#### 4. Registering Physical Printers and Assigning Queues

With the catalog ready, register two printers under **Devices > Devices**, one connected over the network (`TCP`) and the other locally via `USB`:

**Network Printer (TCP)**:

- **General** Block:
  - **Name**: `Printer1`
  - **Available for attributes**: `All Systems` (lets end users install and uninstall it on their own from migasfree-play).
  - **Model**: `AL-M300`
  - **Connection**: `TCP`
  - **Connection Fields**: Enter IP address (e.g., `192.168.1.200`).
- **Logical Devices** Block: Add three logical devices mapping features `BN`, `MP`, and `DUPLEX`.

**Local Printer (USB)**:

- **General** Block:
  - **Name**: `Printer2`
  - **Available for Attributes**: `All Systems`
  - **Model**: `AL-M300`
  - **Connection**: `USB`
- **Logical Devices** Block: Add three logical devices mapping features `BN`, `MP`, and `DUPLEX`.

#### 5. Provisioning and Result on Workstations

Now your users can open `migasfree-play`, see the printers available for their profile or department, and install or remove them in a single click—no admin privileges needed.

When client machines sync (on their scheduled run or via `migasfree sync`):

1. The client automatically installs the `acme-epson-al-m300` driver support package.
2. Configures local CUPS print queues with the selected PPD options and connection URIs.
3. Printers appear ready to use in all desktop applications.
4. If you later change the network printer’s IP or swap a broken unit for another model, the change propagates to every computer on its next synchronization with zero manual intervention.

### Summary (Devices)

By separating manufacturers, models, PPD drivers, and print profiles and linking queues through attributes, printers follow the exact same logic as software: when a computer joins a department it gets its queues (or users pick them from `migasfree-play`), when it leaves it purges them, and if a printer breaks you swap it in one click without touching the workstations.

With printers under control, in Chapter 14 (Release) you step into the module that delivers software across your entire fleet.

## Release (#5)

> > No good thing is pleasant to possess, without friends to share it with.
> > — Seneca.

Having modeled fleet classification, formulas, and attributes in previous chapters, we now reach the engine that distributes, updates, and governs software across workstations: the **Release** module.

Mass software distribution in organizations with thousands of computers poses critical operational challenges:

- **Network Congestion Risk**: Attempting to have thousands of workstations download hundreds of megabytes simultaneously can saturate local subnets and WAN links.
- **Big Bang Service Disruptions**: Rolling out a new software version across all machines at once exposes the entire organization to unforeseen bugs.
- **Repository Heterogeneity**: Coexistence of custom internal software with official third-party repositories.
- **User Autonomy vs. Central Governance**: Balancing centralized administrative control with self-service software installation for end users.

The **Release** module gives you a single, declarative answer to prevent all of these surprises.

In this chapter, you are going to walk through its main building blocks:

- Organizing packages using **Stores**, **Packages**, and **Package Sets**.
- The central delivery engine: **Deployments** (internal and external).
- Progressive, controlled rollout via **Schedules** and **Modular Arithmetic**.
- The graphical end-user self-service catalog: **Applications** and **Categories**.
- Exclusivity and coexistence rules through **Policies**.
- Best practices for the **Release Manager** role.
- A complete, end-to-end corporate release walkthrough.

### Overview (Release)

In migasfree, you don’t deploy software by firing off throwaway scripts that run once and leave you crossing your fingers. Here, you define **how each machine should end up** and the system keeps it that way day after day: on every synchronization, the server calculates which repositories and packages must be installed—or uninstalled—based on the machine’s attributes, the release schedule, and active policies.

The software lifecycle in the Release module follows these sequential stages:

1. **Ingestion and Indexing**: Software packages are uploaded to the project’s Stores. The server normalizes their names, extracts their architecture, and asynchronously regenerates repository indexes and metadata through PMS services (package managers for Debian/APT, RPM, Alpine/APK, Windows/WPT, etc.).
2. **Set Structuring**: Related packages are grouped into Package Sets to make collective assignment easier (for example, “LibreOffice Suite” or “Development Tools”).
3. **Deployment Definition**: **Deployment** policies map packages to target attributes.
4. **Temporal Scheduling**: Using **Schedules** and **Delays**, rollouts are phased over days or weeks.
5. **Graphical Catalog Publication**: Self-service tools are published to **Applications** in `migasfree-play`.
6. **Client Resolution and Convergence**: During synchronization, clients configure sources, resolve dependencies, and converge to the target state.

#### Standard Repositories vs. migasfree Repositories

In standard operating systems, package managers point to remote public repositories that can change or introduce breaking updates without organizational oversight.

To protect the stability of your fleet, migasfree puts a control layer in between:

1. **Upstream Decoupling**: Endpoints never query public external repositories directly; all traffic is mediated by migasfree.
2. **Frozen repositories**: Let you pin (*freeze*) a public repository’s metadata to a specific point in time, updating only the packages your team has tested and approved.
3. **Bandwidth Optimization**: The server caches packages locally, eliminating redundant external WAN downloads across thousands of machines.

During client synchronization (`migasfree sync`), the agent configures local package sources pointing directly to the server.

##### Repository Configuration Files on Workstations

| Package Manager / OS                        | Client Configuration File                      |
|---------------------------------------------|------------------------------------------------|
| **APT** (Debian / Ubuntu)                   | `/etc/apt/sources.list.d/migasfree.list`       |
| **DNF / YUM** (Fedora / RHEL / Rocky Linux) | `/etc/yum.repos.d/migasfree.repo`              |
| **APK** (Alpine Linux)                      | `/etc/apk/repositories.d/migasfree.list`       |
| **ZYpp** (openSUSE / SLES)                  | `/etc/zypp/repos.d/migasfree.repo`             |
| **WPT** (Windows Package Tool)              | Centralized local WPT repository configuration |

### Stores

Navigation: `Release > Stores`

A **Store** is a designated folder on the server where software packages belonging to a project are organized.

> **NOTE:** **The Project as a Release Channel**

Whereas in Chapter 12 (Configuration) the **Project** models the workstation’s operating system distribution and architecture, within the **Release** module it acts as the root delivery channel for software. The entire storage and packaging hierarchy is segregated by project: a package uploaded to a store is exclusively indexed into repositories visible to systems enrolled in that specific project.

Structurally, each store resides in the shared storage path `/public/<project>/<store>/`.

```text
/public/<slug-proyecto>/stores/<slug-almacen>/
```

This lets you organize packages by origin or purpose within the project (for example, `Corporate`, `Third-Party`, or `Drivers`).

#### Storage Lifecycle

- **Automatic Creation**: Created via the web console under **Release > Stores**.
- **CLI upload**: If you run `migasfree upload` specifying a store that does not exist yet, the server automatically creates both the folder on disk and the database record.
- **Safe Cascading Deletion**: If a store is deleted, the server cascades and purges the corresponding filesystem directory along with all associated packages and package sets, preventing orphan files from accumulating in server storage.

### Packages

Navigation: `Release > Packages`

A **Package** is a structured software archive (`.deb`, `.rpm`, `.pkg.tar.zst`, `.apk`, `.wpt`).

It can deliver applications, libraries, configuration files, scripts, or wallpaper assets.

Packages constitute the fundamental units of software governed by the server. They are categorized into two types:

- **Internal**: Packages uploaded straight to your migasfree server (whether built in-house or third-party) that live in a **store** and are distributed via internal deployments. From the web console you can download them whenever needed and inspect their technical metadata from one place.
- **External**: Packages originating from official upstream remote repositories orchestrated by migasfree.

#### Automatic Name Normalization

Each package records its base **Name** (e.g., `google-chrome-stable`), **Version**, **Architecture** (`amd64`, `arm64`, `all`, `x86_64`), **Project**, and **Store**. Upon upload, the server runs a **metadata normalization and inspection** algorithm:

1. Detects file extension and verifies packaging format compatibility.
2. Extracts target CPU architecture from standard package suffixes.
3. Parses package name and version string following packaging standards.
4. Stores the binary in the target store and indexes its control metadata.

#### Uploading from the Command Line

To upload individual packages to the server from a terminal without opening the web browser:

```bash
sudo migasfree upload --file <archivo-paquete>
```

The client uploads the file and triggers automatic PMS repository indexation.

#### Difference between Stores and Repositories

Be careful not to mix up these two concepts on the server:

- **Store**: The directory where uploaded package binaries are organized and stored.
- **Repository**: The signed package index and metadata structure generated by PMS services for client package managers.

#### Detecting and Cleaning Orphan Packages

The web console’s alert center continuously watches your software catalog and flags **Orphan packages**: packages uploaded to a store that are not included in any deployment.

This alerts packagers to obsolete or unreleased packages occupying disk space.

### Package Sets

Navigation: `Release > Package Sets`

A **Package Set** groups multiple packages from a store into a single logical entity.

Its purpose is to simplify administering interrelated software that is usually distributed or updated as a bundle. For example, instead of selecting dozens of individual packages for an office suite or development environment, you define a single set (such as `LibreOffice Suite` or `Development Tools`) inside a project and store.

#### Bulk Upload from the Command Line

In addition to web console management, full directories of packages can be uploaded as a set using:

```bash
sudo migasfree upload --dir <directorio>
```

The command uploads files, creates the store if needed, and groups them into a package set in one step.

### Deployments

Navigation: `Release > Deployments`

A Deployment is the central building block of software delivery in migasfree.

A deployment connects package sources (internal stores or external repositories) with target attributes and progressive rollout schedules.

#### Deployment Configuration

##### Core Parameters of a Deployment

| Parameter                                                  | Operational Function                                                                                                                                                                                                   |
|------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Name**                                                   | Deployment identifier; it is good practice to include the ticket or change ID (e.g., `REQ-8941: OpenSSL Security Patch`).                                                                                              |
| **Project and Domain**                                     | Evaluated operating system and organizational domain (if left blank, it applies fleet-wide; if assigned, editing is delegated to that domain’s administrators).                                                        |
| **Enabled and Source**                                     | Instantly enables or pauses the deployment and selects between **Internal (I)** or **External (E)**.                                                                                                                   |
| **Inc./Excl. Attributes**                                  | Attributes a computer must match (or must not have) to receive this deployment.                                                                                                                                        |
| **Schedule, `start_date`, and `auto_restart`** | Phased rollout schedule, start date, and **Auto restart**: once the full time cycle finishes, it updates the start date to today and restarts the periodic cycle. |
| **Comment**                                                | Recommended technical changelog for auditing updates (e.g., `[alberto@2026-03-09] Added package...`).                                                                                                                  |

##### The Five Package Action Fields

To precisely govern what happens on client endpoints, a deployment provides five distinct package action fields:

Evaluated on every synchronization:

1. **Packages to Install**: Mandatory packages that must be installed and kept present on the system.
2. **Packages to uninstall**: Packages whose removal or purge is enforced on every synchronization if present on the workstation.

Evaluated only upon computer tag changes:

These three fields **do not execute during routine syncs**, but only when an administrator modifies computer tags:

1. **Pre-included Default Packages**: Preparatory dependencies installed prior to applying main packages.
2. **Default included packages**: Packages installed automatically once when the matching tag is assigned to the workstation.
3. **Default excluded packages**: Packages uninstalled automatically once when the matching tag is assigned to the workstation.

Quick comparative example:

- If you put `firefox-esr` in **Packages to install**, migasfree verifies on *every* synchronization that it remains installed; if someone uninstalls it manually, it will be reinstalled on the next cycle.
- If you assign a `ROL-DISENO` tag and place `gimp` in **Default included packages**, the workstation installs it once when receiving that tag; if the user later removes it from `migasfree-play`, migasfree respects their choice and does not force it back (unless you remove and reassign the tag). Likewise, putting a package in **Default excluded packages** uninstalls it only at the moment the machine acquires the tag.

##### Internal vs. External Source

- **Internal Source (I)**: packages are served from server stores in a signed repository by selecting **Available packages** and **Available package sets** (if an endpoint already has an earlier version installed, it upgrades automatically).
- **External Source (E)**: links to a remote repository specifying **Base URL**, **Suite** (`bookworm`, `noble`, `stable`…), **Components** (`main contrib non-free`), **Options** (`[arch=amd64]`, GPG keys…), cache **Expiration** in minutes (default `1440` = 24h), and **Frozen** (when checked, locks current metadata and prevents upstream refreshes regardless of expiration).

##### Deployment Actions

The web console provides two powerful maintenance actions on deployments:

- **Regenerate metadata**: Rebuilds repository indexes in the background.
- **Copy Deployments Between Projects**: A migration wizard that duplicates a deployment to another project:
  1. Creates corresponding stores in the destination project.
  2. Copies package binaries in shared storage.
  3. Registers packages and sets linked to the new project.
  4. Clones the deployment and regenerates destination repository indexes.

If you need ready-to-copy templates for external sources (Ubuntu, Debian, PPA, Fedora, Alpine, or federated servers), see Recipes.

### Schedules

Navigation: `Release > Schedules`

Simultaneous software rollouts across thousands of endpoints risk network congestion and widespread disruption if an unpredicted defect arises.

A **Schedule** (for example, `SLOW`, `STANDARD`, `PILOT-SITES`, or `EMERGENCY`) defines a phased rollout plan that paces delivery over time, splitting the fleet into progressive groups and stages.

> **WARNING:** **Do not trigger a Big Bang at 8:00 AM**: pushing a 300 MB browser or office suite update across the entire fleet with zero delay multiplies the impact of any incompatibility and floods support in minutes. With a staggered schedule, you sleep soundly while migasfree paces the rollout.

#### Delay Rules

A schedule is composed of one or more **Delay Rules** (*Schedule Delays*):

- **Delay**: Number of working days (excluding weekends) to wait before initiating this phase.
- **Duration**: Number of working days over which the rollout is evenly staged.
- **Attributes**: Attributes a computer must match to enter that phase (for instance, test group on delay 0, pilot sites on delay 3, and the rest of the fleet on delay 7).

> **NOTE:** **Union between Included attributes and Schedule:** when a deployment sets both **Included attributes** and a **Schedule**, both criteria are combined (**union**). Machines listed in *Included attributes* receive the deployment immediately starting on `start_date` (handy for testing early on pilot machines like `CID-1`), while the rest of the machines covered by the *Schedule* roll out progressively according to their slot.

For example, inspect the built-in schedule `4 weeks (by MID)` in the web console:

- **Delay**: `0` (starts immediately on deployment start date).
- **Duration**: `20` (staged evenly over 20 working days, exactly 4 calendar weeks).
- **Attributes**: `All Systems`.

With this rule, the server splits your fleet into 20 groups and releases the update to one group each business day—in practice, roughly 5% of your machines receive it each day.

#### Modular Arithmetic Staged Rollout Algorithm (MID)

To spread computers evenly and without guesswork inside a delay window over its duration, the migasfree backend uses the **modulo** operation (the remainder of integer division) on each machine’s permanent unique identifier (its `CID` or `id` field in the database):

The **modulo operation** computes the remainder of dividing the machine’s numeric ID (MID) by the total duration in days:

- Remainder **0**: Receives update on **Day 1**.
- Remainder **1**: Receives update on **Day 2**.
- Remainder **2**: Receives update on **Day 3**.
- Remainder **3**: Receives update on **Day 4**.
- Remainder **4**: Receives update on **Day 5**.

This algorithm provides distinct advantages:

1. **Uniform Load Balancing**: Request and download rates remain steady without network spikes.
2. **Absolute Determinism**: Requires no volatile runtime tracking; every computer calculates its assigned phase mathematically.
3. **Immediate Incident Mitigation**: If support reports a defect on Day 1, disabling the deployment instantly halts rollout for the remaining 95% of the fleet.

#### Corporate Rollout Schedule Strategies

Enterprise IT departments typically maintain three standard schedule templates:

##### Typical Schedule Strategies and Templates

| Schedule Type         | Use Case                                                                          | Recommended Phases and Delays                                                                                                                                                                                              |
|-----------------------|-----------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **SLOW**              | Major OS upgrades, core desktop suites, critical line-of-business applications.   | * Delay 0 (Duration 1): IT Support Team (`GRP-IT`); * Delay 5 (Duration 2): Pilot User Groups (`PILOT`); * Delay 10 (Duration 3): General Departments; * Delay 15 (Duration 10): Entire Fleet (`SET-All Systems`) |
| **NORMAL**            | Routine application updates, minor utilities, routine maintenance patches.        | * Delay 0 (Duration 1): Pilot Group (`PILOT`); * Delay 3 (Duration 5): Entire Fleet (`SET-All Systems`)                                                                                                                 |
| **URGENT / ZERO-DAY** | Critical security patches addressing actively exploited zero-day vulnerabilities. | * Delay 0 (Duration 1): Rapid Validation Group; * Delay 1 (Duration 2): Entire Fleet (`SET-All Systems`)                                                                                                                |

#### Timeline Visualization and Lifecycle

Assigning a schedule to a deployment displays an interactive timeline widget in the web console showing current phase progress.

**Post-Rollout Consolidation**: Once a staged deployment finishes its duration and reaches 100% of machines:

1. Move consolidated packages into the permanent **Base Permanent Deployment**.
2. **Disable** (do not delete) the temporary staged deployment to maintain historical auditability.

#### Case Study: Hardware Remediation Using PCI Attributes

Imagine that an anomaly shows up across a heterogeneous fleet: certain computers suffer random graphical session crashes caused by an incompatibility with the acceleration method of a specific graphics driver (for example, integrated Intel cards identified as `PCI-8086:1912` on a particular chassis model).

After verifying in the lab that an Xorg configuration directive (packaged in `acme-intel-graphics-fix`) resolves the issue, the support team needs to roll it out to the 120 affected production computers:

1. **Exact Hardware Targeting**: Because the PCI inventory formula has automatically generated the `PCI-8086:1912` attribute on the affected machines, the deployment does not require manually tagging any workstation or looking up serial numbers.
2. **Staged Rollout with Schedule**: Since this touches the graphics subsystem and we want to watch for side effects without flooding the help desk, we create a dedicated schedule for the `PCI-8086:1912` attribute spanning 20 business days.
3. **Controlled Rollout**: The server releases the package at a pace of roughly `120 / 20 = 6` computers per day. If any unexpected side effect arises, the support team can pause the deployment immediately before it hits the rest of the fleet.

### Applications

Navigation: `Release > Applications`

While deployments manage core corporate software quietly in the background without bothering the user, the **Applications** catalog is the self-service store accessible through the `migasfree-play` desktop app.

Through `migasfree-play`, end users can browse, install, and uninstall authorized organizational software with a single click.

#### Catalog Configuration

Besides its name, **Category**, **Icon** (SVG/PNG/WebP/JPG), and the **Attributes** making it visible in `migasfree-play`, each application defines three key settings:

- **Access level**: **User (U)** lets end users install and uninstall without elevated privileges; **Administrator (A)** requires local administrator rights.
- **Score**: Institutional prominence from 1 to 5 stars used to rank apps on the catalog home view.
- **Description (Markdown)**: Supports rich formatting and is indexed alongside the app name. A handy trick to encourage free-software adoption is mentioning proprietary equivalents (for instance, on **GIMP**:  *“Free alternative to Photoshop”*) so users find it regardless of which name they search for.

#### Packages by Project

A single conceptual application (like “LibreOffice Suite”) may require different package names across distributions (e.g., `libreoffice-fresh` on Fedora vs. `libreoffice` on Debian).

Through the **Packages by Project** relationship, you assign each application the exact list of native packages to install for every active project in your organization.

### Application Categories

Navigation: `Release > Application Categories`

An **Application Category** (needing only a name such as `Office`, `Education`, `Design & Multimedia`, `Development`, or `Utilities`) organizes the catalog into intuitive thematic sections in `migasfree-play`.

### Policies

Navigation: `Release > Policies`

In advanced software management, not all deployment rules follow static inclusion criteria; some require mutual exclusivity and conditional precedence.

#### Why use Policies instead of multiple Deployments?

Imagine we want a specific group of workstations (for instance, exam classroom computers) to have a restricted assessment tool installed, while at the same time that software must remain **strictly forbidden and uninstalled** on every other computer in the center.

Without policies, the only way to achieve this would be:

1. Create an attribute set for the exam classroom (for example, `SET-AULA-EXAMEN`).
2. Create a complementary set (including `SET-All Systems` and excluding `SET-AULA-EXAMEN`).
3. Create a first deployment targeting `SET-AULA-EXAMEN` that forces installation of the package.
4. Create a second deployment targeting the complementary set that forces removal of the package.

That manual approach breaks fast and becomes painful to maintain as exclusions grow. A **Policy** solves this challenge cleanly through conditional, priority-ordered installation and removal rules.

#### Structure of a Policy and Its Groups

A policy starts with its general settings: name, comment, **Enabled** status, and the **Included and excluded attributes** that define which machines it applies to. From there, its behavior relies on two components:

- **Exclusive**: when enabled, as soon as a machine matches a priority group, the server instructs it to uninstall the applications from all other groups in that policy.
- **Policy groups**: one or more levels ordered by integer **Priority** (lower number = higher priority), each with its own **Included/excluded attributes** and list of **Applications**.

#### How the Server Evaluates a Policy

During client synchronization:

1. The server verifies the policy is **Enabled** and the client matches root attributes.
2. Evaluates policy groups in ascending order of **Priority**.
3. Upon finding the first matching group:
   - Injects installation directives for all applications in that group.
   - If **Exclusive** mode is active, automatically instructs the client to uninstall all applications from all other groups in this policy.
   - Halts policy evaluation for that computer, guaranteeing mutually exclusive configuration.

#### Practical Example: USB Storage Control in Classrooms

A classic requirement in educational centers is restricting USB flash drive access during exams:

1. Create the application `USB-LOCK` in the catalog.
2. Create an exclusive policy with the following parameters:
   - **Name**: `Classroom USB Storage Control`
   - **Exclusive**: Checked (True)
   - **Included Attributes**: `SET-All Systems`
   - **Group Priority 1** (Teachers): Attributes: `USR-teacher` | Applications:  *(none)*
   - **Group Priority 2** (Students and General Users): Attributes: `SET-All Systems` | Applications: `USB-LOCK`

**Evaluation Outcome**:

- **When a teacher logs in (`USR-teacher`)**: Priority 1 matches; no restrictions apply, and `USB-LOCK` is uninstalled if present.
- **When a student logs in**: Priority 1 does not match; Priority 2 evaluates and enforces `USB-LOCK` automatically.

### Hands-on Case Study

To consolidate all studied concepts, we will walk through a complete end-to-end workflow: deploying the knowledge management app Obsidian (distributed as a standalone `.deb` package without an official APT repository) with staged rollout and self-service catalog publication.

#### Step 1: Uploading the Package to the Store

Download the `.deb` package from official releases on GitHub ([obsidianmd/obsidian-releases](https://github.com/obsidianmd/obsidian-releases/releases)) and upload it to the server:

```bash
wget https://github.com/obsidianmd/obsidian-releases/releases/download/v1.13.7/obsidian_1.13.7_amd64.deb
sudo migasfree upload --file obsidian_1.13.7_amd64.deb
```

The upload wizard will prompt for credentials:

- **User**: Authorized packager username.
- **Password**: Packager password.
- **Project**: `FWM`
- **Store**: `others`

The command uploads the binary and registers package metadata in the database.

Notice that an orphan package named `obsidian_1.13.7_amd64.deb` appears in the alert center. If you edit it and click the info icon, under **Info** you will see that the package’s technical PMS name is simply `obsidian` (from the `Package` field); hold onto that exact name because you will need it next.

#### Step 2: Creating the Deployment with Staged Schedule

Under **Release > Deployments**, create a deployment to distribute Obsidian:

- **Name**: `Obsidian`
- **Project**: `FWM`
- **Origin**: `Internal`
- **Available Packages**: Select `obsidian`.
- **Schedule**: Select `4 weeks (by MID)`.

With this configuration, the server generates the signed repository index.

However, to perform an immediate test on our lab workstation (`CID-1`) without waiting for its scheduled turn, we specify its attribute (in a deployment, *Included attributes* and *Schedule* work as a union: included computers receive the change from the start date, while the rest progress according to their turn):

- **Included Attributes**: `CID-1`

Save the deployment and test installation on the client:

```bash
sudo migasfree sync
sudo migasfree install obsidian
sudo migasfree purge obsidian
```

The `migasfree sync` command updates repository sources in `/etc/apt/sources.list.d/migasfree.list`.

> **NOTE:** Commands `migasfree install` and `migasfree purge` provide distribution-agnostic package management.

#### Step 3: Publishing to the migasfree-play Graphical Catalog

In the web console under **Release > Applications**, add the application:

- **Name**: `Obsidian`
- **Category**: `Office`
- **Level**: `User` (installable without root privileges).
- **Score**: 4 stars.
- **Icon**: Upload an Obsidian logo image.
- **Available for Attributes**: `All Systems`
- **Description**:  *«Powerful knowledge base and Markdown note editor.»*
- **Projects**: Click *Add another project*:
  - **Project**: `FWM`
  - **Packages to Install**: `obsidian`

With this configuration, the application is published in the end-user store.

#### Step 4: Verification on Client Workstations

Upon synchronizing the test machine (or any endpoint reaching its scheduled rollout day):

```bash
sudo migasfree sync
```

1. The client updates its repository sources in `/etc/apt/sources.list.d/migasfree.list`.
2. Repository indexes refresh on the fly.
3. The user opens `migasfree-play` and sees Obsidian available for one-click installation.

#### Step 5: Post-Rollout Consolidation

After the four-week schedule completes and all endpoints have updated, consolidate the deployment into the permanent base repository and disable the temporary deployment.

### Decision matrix: which piece to use in each case

After walking through the entire declarative modeling block, it helps to keep a quick reference at hand to pick the right migasfree mechanism without overlapping rules:

#### Quick guide to choosing the right abstraction in migasfree

| Piece             | Use it when you need to…                                                                                                  | Avoid using it to…                                                                                          |
|-------------------|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| **Project**       | Separate real OS platforms and versions (e.g., `Debian-13`, `Windows-11`) with their own repositories.                    | Split classrooms, sites, or departments running the same OS (that duplicates repositories and deployments). |
| **Formula**       | Automatically classify computers based on a measurable technical fact (network, hardware, disk, package version).         | Represent arbitrary organizational groupings that cannot be deduced from the machine.                       |
| **Singularity**   | Adapt a specific formula’s script for platform or architecture exceptions (e.g., Linux versus Windows).                   | Create general business rules or segment applications.                                                      |
| **Tag**           | Manually assign an administrative role or location that no formula can guess (`ROL-CONTABLE`, `UBI-PLANTA-2`).            | Group workstations by physical or network traits that formulas already track automatically.                 |
| **Attribute set** | Build dynamic groups by combining existing attributes (`OR` / `NOT`) or nesting other sets.                               | Maintain endless hand-written lists of `CID` identifiers when a subnet or formula exists.                   |
| **Deployment**    | Serve internal or external repositories and enforce mandatory or prohibited packages for a target audience.               | Express complex mutual exclusions across prioritized alternative groups.                                    |
| **Schedule**      | Stagger a heavy or sensitive deployment over business days to protect bandwidth and catch early failures.                 | Deliver critical emergency security patches that must reach the whole fleet today.                          |
| **Policy**        | Resolve mutually exclusive priority-ordered rules (first matching group wins) without maintaining complementary sets.     | Handle simple deliveries where all groups accumulate software without interfering.                          |
| **Application**   | Publish a self-service graphical catalog in `migasfree-play` so users can install approved software without admin rights. | Enforce mandatory corporate software or base patches that must stay installed without user intervention.    |

### Summary (Release)

With Stores, Internal and External Deployments, staggered Schedules, the `migasfree-play` catalog, and priority-based Policies, you have full control over what software lands on each computer and when—without ever pushing blind mass updates.

All of this delivery assumes, of course, that the operating system is already installed on your workstations. In Chapter 15 (Golden Images) we close the modeling block by seeing how to define and build that base system with **MGI** before moving on to the client Triad.

## Master Images

> > First, solve the problem. Then, write the code.
> > — John Johnson.

We have now covered the declarative modeling of migasfree: first the organizational structure with Projects, Formulas, and Attributes (Chapter 12); then hardware and peripheral fleet governance with Devices (Chapter 13); and finally, the software delivery and lifecycle engine with Deployments, Schedules, and Policies (Chapter 14).

From the **Master Images** (*migasfree Golden Images* or **MGI**) module, we have already experienced a practical introduction: in Chapter 6 we used the `fwm` template to clone a workstation using MCS. Now we will study in depth how this base image generation engine operates.

In traditional systems administration, that base was built by hand in a slow, hard-to-audit process:

- A technician manually installed an operating system on a reference computer.
- Configured applications, removed temporary users, and ran cleanup scripts.
- Captured the disk using static sector-level cloning tools (Clonezilla, Ghost, Partimage).

If you have ever lived through the classic “golden PC” tucked under the workshop desk that nobody dares touch for fear of breaking this year’s image, you already know how that story ends: images rot, nobody remembers what commands were run on that machine, and any change forces you to start over from scratch.

In the first decade of the 21st century, **Infrastructure as Code** (*IaC*) established that provisioning servers, networks, and storage can be described as versionable, reproducible, and auditable software rather than configured by hand. In that same spirit, migasfree applies this philosophy to the **base operating system**, defining images as [IaC](https://en.wikipedia.org/wiki/Infrastructure_as_code) code: declarative, automated, and reproducible:

- Images are defined via structured templates, Dockerfile recipes, YAML partition schemes, and Jinja2 provisioning scripts.
- Builds run unattended on the server inside Docker containers.
- The output is optimized master images ready to deploy and clone—something you will inspect up close in Chapter 18 (MCS).

In this chapter, you will walk through all four levels of MGI in the web console—**Configurations**, **Flavours**, **Releases**, and **Builds**—so you know what to enter in every form and how the engines materialize your images.

> **NOTE:** **The foundation is already set**: In Chapter 6 (Provisioning) you walked through the complete MGI workflow with the `fwm` template and its build and deployment cycle. In this chapter we take that practice as understood and focus on **how to model**: each form’s fields, the underlying YAML/Dockerfile templates, and the build engines.

Before proceeding, a word of caution: MGI **Releases** represent formal versioning of master images (for example, `v1.0`). They have nothing to do with the **Release** module of the web console, which we studied in Chapter 14 and which governs software delivery. They share only the name: they are two independent mechanisms that coexist within the platform. Notice the nuance: in MGI you *release* image versions, and in the console you *release* software.

### Overview (Master Images)

The **Master Images** module allows designing and building operating system images completely from code and web console definitions.

The workflow combines the four levels you already know from Chapter 6, organized into two synchronized phases:

- **Server-side build (CI)**: You define the base configuration and its flavours, create a release, and launch the build. The server queues the job in the background (using its Celery task manager), spins up the Docker containers, and generates the compressed image files.
- **Publish for cloning (CD)**: Once you sign off on it, you publish the image to the migasfree web repository so it becomes available in MCS (*Migasfree Clone System*), whose deployment workflow you will cover in detail in Chapter 18.

Before examining each form in detail, it is helpful to recall that in Chapter 6 (Provisioning) we imported the `fwm` project template: its actual configuration serves as an ideal reference to illustrate exactly what to declare in each field.

### Configurations

Navigation: `Master Images > Configurations`

A **Configuration** represents the master template that defines the technical foundation of the operating system.

Each configuration is linked to a single migasfree project and target CPU architecture.

#### Form Fields

The configuration form models the complete system recipe:

- **Project**: The migasfree project the image belongs to (e.g., `FWM`, `AZL-22`).
- **Template Identifier**: Internal template key (e.g., `fwm`, `debian-13`).
- **Build type and image format**: Defines the builder engine and output format. Currently the platform produces **Docker** (*rootfs* built in a multi-stage container leveraging layer caching) in **RAW** format (raw partitions split into `SYSTEM.raw` and `HOME.raw` so the OS can be reinstalled without overwriting user data).

  > **NOTE:** In the current release only **Docker** and **RAW** are operational; **QEMU** engines (*Preseed/Kickstart* and *Unattended* for Windows) and **WIM** and **SquashFS** formats are planned for future versions.

- **Base Operating System**: Upstream reference distribution (e.g., `Debian 13 (Trixie)`).
- **Partition Scheme**: YAML file (`partition.yml`) defining the disk layout (EFI, root, swap, home) and filesystem types (ext4, btrfs, ntfs).
- **Provisioning script**: Jinja2 template executed by **MCS** on the cloned machine after writing blocks to disk. Its header declares the interactive variables prompted to the technician (`# --- MCS Variables ---`), configures network identity, and regenerates host SSH keys:

  ```bash
  #!/bin/bash
  # --- MCS Variables ---
  # variables:
  #   hostname:
  #     label: "Hostname"
  #     default: ""
  #     required: true
  # ---

  echo "{{ hostname }}" > /etc/hostname
  if [ -f /etc/hosts ]; then
      sed -i '/\blocalhost\b/s/[^[:space:]]\+$/{{ hostname }}/' /etc/hosts
  fi
  rm -f /etc/ssh/ssh_host_*_key*
  ssh-keygen -A
  ```

- **Dockerfile**: Jinja2 template that builds the *rootfs* layer by layer using the flavor variables (`{{ base_os }}`, `{{ server }}`, `{{ project_name }}`, `{{ tags }}`, `{{ timezone }}`…). A real excerpt from the official template shows how it tricks registration without a BIOS, preinstalls flavor software, and sanitizes the image before packaging:

  ```dockerfile
  # 1. Shim temporal de dmidecode (el contenedor carece de SMBIOS real) y sync inicial
  RUN apt-get install -y --no-install-recommends dmidecode && \
      mv /usr/sbin/dmidecode /usr/sbin/dmidecode.real && \
      echo '#!/bin/bash' > /usr/sbin/dmidecode && \
      echo 'if [[ "$*" == *"system-uuid"* ]]; then echo "{{ system_uuid }}";' \
           'elif [[ "$*" == *"-t 0"* ]]; then echo "SMBIOS 3.5.0 present.";' \
           'else /usr/sbin/dmidecode.real "$@"; fi' >> /usr/sbin/dmidecode && \
      chmod +x /usr/sbin/dmidecode && \
      echo "mci-builder" > /etc/hostname && \
      USER=root migasfree conf --server {{ server }} --project {{ project_name }} \
        --computer-name mci-builder && \
      echo "y" | USER=root migasfree register && \
      USER=root migasfree tags --communicate {{ tags }} && \
      USER=root migasfree sync && apt-get clean

  # 2. Trazabilidad de la imagen y limpieza del estado temporal del builder
  RUN cat <<EOF > /etc/migasfree-golden-image.json
  {
    "server": "{{ server }}",
    "project_slug": "{{ project_slug }}",
    "flavour": "{{ flavour_name }}",
    "release": "{{ release_name }}",
    "base_os": "{{ base_os }}",
    "tags": "{{ tags }}"
  }
  EOF
  RUN USER=root migasfree conf --computer-name "" && \
      rm -rf /var/migasfree-client && \
      mv /usr/sbin/dmidecode.real /usr/sbin/dmidecode
  ```

  Beyond that core, the full recipe installs the server’s CA and APT sources, prepares `initramfs` (`MODULES=most`) and GRUB for BIOS/UEFI boot, and creates the local user and network setup.

### Flavours

Navigation: `Master Images > Flavours`

A **Flavour** defines a specific functional variant built upon a master configuration.

In an enterprise, it is common to require multiple variants of the same OS: one for general office desktops, another for classrooms, another for engineering workstations, and another for branch servers.

Instead of duplicating full configurations, this model provides decisive advantages:

- **Centralized Maintenance**: Core engineering (partitioning, GRUB, repositories, base recipes) is defined once in the configuration; improvements are automatically inherited by all flavours, following the [DRY](https://en.wikipedia.org/wiki/Don%27t_repeat_yourself) principle.
- **Declarative Customization**: Each flavour only specifies its identity variables, default credentials, localization settings, and **migasfree tags** (`{{ tags }}`).
- **Server Convergence**: Thanks to injected tags, during build time the client executes `migasfree sync` and installs the exact software governed for that profile.
- **Fast Layered Builds**: Sharing the same base image minimizes build times and optimizes storage.

#### Grouped fields

- **Identity and state**: inherited master **Configuration**, **Flavor name** (`Desktop`, `Server`…), **Description** shown in the MCS menu, **Enabled**, and initial **Hostname** (`{{ hostname }}`).
- **Localization and access**: **Default user** (`{{ user }}`) and **Password** (`{{ password }}`), tzdata **Timezone** (`{{ timezone }}`), keyboard layout (`{{ keymap }}` and `{{ keyboard_model }}`), and console encoding (`{{ charmap }}` and `{{ codeset }}`).
- **Associated tags**: migasfree server attributes (e.g., `FLV-LXDE` or `KERNEL-VIRTUAL`) injected as `{{ tags }}`.

#### Injecting migasfree Tags into the Base System

Integration between MGI and the migasfree server happens in two coordinated stages so cloned images never share a registration identity:

1. **During build**: the builder (`mci-builder`) runs `migasfree tags --communicate {{ tags }}` and `migasfree sync` to preinstall the flavor’s packages and kernels. It then saves those tags into `/etc/migasfree-golden-image.json` and removes `/var/migasfree-client` along with the temporary hostname so no trace of the build UUID remains.
2. **On first boot after MCS cloning**: after writing the disk image, MCS reads `/etc/migasfree-golden-image.json` and reports those tags to the server via `migasfree tags --communicate`, so each cloned computer registers with its own real hardware and immediately inherits the chosen profile’s software and directives.

### Releases

Navigation: `Master Images > Releases`

A **Release** represents a frozen, versioned snapshot of a master configuration.

It allows maintaining rigorous version control over Golden Images (e.g., Release `1.0`, Release `2.0`).

#### Form Fields (Master Images)

- **Configuration**: Master configuration whose state is snapshot.
- **Version**: Formal version string (e.g., `1.0`, `2024.1`).
- **Release Notes**: Summary describing the purpose and updates included in the release.

#### Consolidating Updates

It is good practice to cut new **MGI releases** periodically to bake accumulated updates directly into the base image, preventing newly cloned machines from downloading dozens of packages on their first boot.

#### Launching Builds

From the release detail view, the builds section includes the **Launch Build** button. Clicking it automatically triggers background build tasks for all active flavours linked to that configuration.

### Builds

Navigation: `Master Images > Builds`

A **Build** is the **actual execution of an image generation task** in the cluster.

#### Build Lifecycle

Building an operating system image is heavy on CPU, storage, and network. For that reason, migasfree dispatches builds asynchronously in the background via Celery workers:

1. **Queued**: The administrator requests a build; the task enters the Celery queue.
2. **Running**: A worker container picks up the task, downloads base packages, and compiles the image.
3. **Completed**: The build finishes successfully; the compressed `.mgi` file is saved to `/pool/mgi/`.
4. **Failed**: If an error occurs during package download or recipe execution, the build fails and logs are saved for diagnosis.

Each build record lets you track the entire process: the compiled release and flavour, the background task ID (Celery), its status, and the start and end timestamps. It also includes the image size and download URI, the full log, the **Publish / Unpublish** toggle in the MCS catalog, and direct download buttons.

#### Publishing for Deployment

For quality control and safety, **a newly completed build is not visible in MCS by default**.

This allows administrators to test and validate images in test environments before production release:

1. **Prior Validation**: Technicians can download and test the image on lab machines.
2. **Formal Promotion**: Once verified, the administrator clicks the **Promote** button on the build record.

   ```text
   https://<FQDN_SERVIDOR>/pool/mgi/
   ```

3. **Visibility in MCS (\*Promoted Settings\*)**: in the MCS cloning system, the **Network Clone** menu only shows images that have been published (*promoted* to production) by default. However, to test unpublished images, you can open the **Settings** menu in MCS and set **Promoted** to `false`, revealing every image available on the server.

You will dive into the hands-on cloning details with MCS—network or USB deployment, partitioning, preserving user data, and initial sync—in Chapter 18 (MCS).

### Summary (Master Images)

With **MGI** you leave hand-cloned images behind: you define the base system in a versioned recipe (Configuration, Flavours with tags, Releases, and Docker Builds) and the server produces reproducible RAW images ready to clone.

With the base system defined, we close the modeling block. In the next block we will see how the client Triad keeps workstations up to date and, in Chapter 18, how to roll these images out at scale with **MCS**.

## C. Client

This final block of Part III closes the loop: after defining server infrastructure and modeling policies in the web console, we shift focus to **client endpoints**—where configurations come alive every day—and the tools to deploy and clone the entire fleet.

Across three chapters we will explore the pieces that complete the mechanism:

- Chapter 16 (Client Environment): the Client Triad (`migasfree-client`, `migasfree-agent`, and `migasfree-play`) in GNU/Linux environments, its synchronization lifecycle, and operational mechanisms.
- Chapter 17 (Windows Environment): seamless integration of Microsoft Windows endpoints into the platform using Windows Package Tool (WPT) and the hardware inventory emulator.
- Chapter 18 (MCS): bare-metal mass provisioning with migasfree Clone System, network and local cloning, and home directory preservation.

Upon completing this block, you will have the complete picture of migasfree: from abstract definitions on the server to daily execution on endpoints. With that solid foundation, we will be ready to make the leap into governing a fleet in real production.

## Client Environment

> Perfection is achieved, not when there is nothing more to add, but when there is nothing left to take away.
> — Antoine de Saint-Exupéry

In the previous chapters, you walked through the server infrastructure: its microservices, the web console, policy modeling, and release stores. Yet all of that central machinery would fall short without the tools running at the final destination: **your managed machines**.

The client workstation is where everything you configured on the server turns into action. Each managed computer doesn’t just sit around waiting blindly for orders: it inspects its hardware, opens an encrypted connection to the server, checks which packages and printers belong to it, applies them using its native package manager (`apt`, `dnf`, `wpt`…), and leaves a secure remote support channel ready.

In this chapter, you are going to get to know the three pieces that bring the client side to life: the convergence engine [migasfree-client](https://github.com/migasfree/migasfree-client), the secure remote-access agent [migasfree-agent](https://github.com/migasfree/migasfree-agent), and the self-service catalog [migasfree-play](https://github.com/migasfree/migasfree-play).

### The Triad

On computers managed by migasfree, up to three specialized components coexist with clearly differentiated yet closely coordinated roles (although on headless servers the visual layer of `migasfree-play` is omitted):

1. **migasfree-client (Synchronization and Convergence Engine)**: Executes periodically via system timers or at user login. It is the universal and essential component on every computer (workstation or server): it discovers hardware, queries assigned directives on the server, computes state differences, and applies required modifications using the operating system’s native package manager (APT, DNF, Pacman, APK, or WPT).
2. **migasfree-agent (Support Tunnel and Remote Access)**: Maintains a continuous, secure link with the server via WebSockets and mTLS. It facilitates immediate remote access (SSH, VNC, RDP) and launches synchronizations from the web console without open firewall ports or VPN tunnels.
3. **migasfree-play (Visual Self-Service Catalog)**: The desktop application accessible to end users in graphical environments (X11, Wayland, or Windows). It provides a visual catalog of authorized applications published for the machine based on its attributes, allowing users to install or uninstall software with a single click and without administrative privileges (`sudo`). On headless servers, this component is omitted.

This separation of roles gives you both flexibility and security: your users get a clean graphical store without local admin privileges, while servers are managed cleanly with minimal overhead and zero manual intervention.

### migasfree-client

[migasfree-client](https://github.com/migasfree/migasfree-client) is the core component running on every managed computer. Written in Python and built to use minimal resources, it fits smoothly into the host operating system.

#### Practical CLI usage

Even though the client runs in the background, the CLI is very handy for diagnosing a specific machine in seconds:

```bash
# 1. Confirmar qué perfil tiene el servidor y su identificador CID
migasfree info
migasfree attributes --cid

# 2. Comprobar qué paquetes tiene disponibles y forzar una traza si falla el sync
migasfree search firefox
sudo migasfree --debug sync
```

To inspect the remaining subcommands (`tags`, `install`, `purge`, `upload`, `import-mtls`…), see the CLI Reference.

#### The Convergence Lifecycle Step by Step

Each time a synchronization executes (via `migasfree sync` or automated triggers), the client executes a deterministic six-phase cycle:

1. **Phase 1 — mTLS Negotiation, Availability, and Pre-Hooks**: The client establishes an encrypted TLS session, verifies server availability, validates its mTLS certificate, and executes scripts in `/etc/migasfree-client/pre-sync.d/`.
2. **Phase 2 — Attribute and Fault Evaluation and Reporting**: The client executes active formulas, generates identifying attributes, runs fault diagnostic checks, and submits collected metrics to the server.
3. **Phase 3 — Software Convergence with the PMS**: Based on received directives, the client configures repository sources, downloads required packages, and performs atomic install/purge transactions with the native package manager.
4. **Phase 4 — Hardware Inventory (On Demand)**: If the `Upload_Hardware` directive is enabled and the server requires a capture (because the machine is new or a component has changed), the client runs a full hardware scan using `lshw` and updates the inventory on the server.
5. **Phase 5 — Logical Device Synchronization (Printers)**: Evaluates assigned logical devices, installs missing PPD drivers, and configures local CUPS print queues.
6. **Phase 6 — Final Attributes (\*Traits\*), Change Scripts, and Wrap-up**: The client downloads the complete list of attributes computed for it by the server (*traits*). If it detects changes since the previous synchronization (for example, the user or IP has changed), it runs the scripts located in `events.d/`. Finally, it executes the wrap-up scripts in `post-sync.d/`, reports any errors that occurred during the session, and closes the synchronization by sending the start time (`start_date`) and the PMS status (`pms_status_ok`).

#### Traits and Extension Points

The **traits** represent the runtime snapshot of all attributes, tags, and deployments assigned to the machine by the server.

During Phase 2, the client only knows its raw attributes. In Phase 6, after server resolution, it receives the complete list of assigned traits.

```bash
# Consultar todos los traits consolidados del equipo
sudo migasfree traits

# Filtrar por prefijo (por ejemplo, USR)
sudo migasfree traits USR

# Obtener el valor exacto de un prefijo (por ejemplo, USR)
sudo migasfree --quiet traits USR value
```

To enable local customization without breaking the declarative model, the client provides two extension mechanisms:

- **Startup and Wrap-up Scripts (`pre-sync.d/` and `post-sync.d/`)**: Always run at the start (Phase 1) and end (Phase 6) of synchronization, letting you prepare the environment before connecting or run cleanup tasks once finished.
- **Attribute-Change Scripts (`events.d/<prefix>/`)**: Run during Phase 6 only if a trait has changed compared to the previous synchronization (for example, if the machine changes user or IP).

> **NOTE:** The detailed structure of these directories, available environment variables, and script examples are described in Client Settings.

#### Key paths and scheduled execution

On GNU/Linux, the client follows the FHS standard: `/etc/migasfree.conf` for configuration, `/var/migasfree-client/mtls/` for mTLS certificates, and `/usr/share/migasfree-client/` for lifecycle hooks. On headless machines or servers (where `migasfree-play` does not run), unattended convergence is handled by a Systemd Timer using `RandomizedDelaySec`: that random stagger prevents simultaneous stampedes against the server on the hour. The full table of paths (Linux and Windows) and timer setup is detailed in Client Settings.

### migasfree-agent

Traditionally, remote technical support has depended on third-party tools, insecure NAT port forwarding, or complex VPN clients that degrade user experience. [migasfree-agent](https://github.com/migasfree/migasfree-agent) solves this through an architecture of reverse WebSocket tunnels and **controlled remote execution**.

#### Reverse Tunnel Architecture

Instead of listening for incoming connections, `migasfree-agent` initiates an outbound WebSocket connection to the server on port 443:

When a technician requests a remote session from the web console:

1. The server notifies the agent across the existing tunnel.
2. The agent establishes a multiplexed sub-tunnel for the requested protocol (SSH, VNC, RDP).
3. Traffic flows encrypted end-to-end without the endpoint exposing open inbound listening ports.

#### Security and Command Whitelisting

To protect endpoint integrity and eliminate attack vectors:

- **Authenticated Tunnels**: Every connection requires mutual cryptographic verification (mTLS) with dedicated ephemeral tokens.
- **Remote execution whitelist**: In addition to interactive tunnels, the agent allows the server to request unattended remote command execution (such as forcing an immediate sync with `migasfree sync`). Executable commands are restricted by design to the `migasfree` binary (Command Whitelist), without *shell* interpretation, as summarized in Client Settings.

#### Service Management

The agent runs as a continuous system service managed by systemd:

```bash
# Consultar el estado del agente de acceso remoto
systemctl status migasfree-agent

# Inspeccionar los registros en tiempo real
journalctl -u migasfree-agent -f

# Reiniciar el agente tras cambios de red
sudo systemctl restart migasfree-agent
```

### migasfree-play

[migasfree-play](https://github.com/migasfree/migasfree-play) brings the power of centralized management to the end user through a clean graphical interface built with **Electron**, **Vue 3**, and **Quasar Framework**.

#### Login Synchronization

The primary job of `migasfree-play` is keeping each workstation converged right on time. As soon as a user starts a graphical session, the app automatically triggers a server sync to apply assigned directives and packages. If the machine stays powered on without rebooting, the run repeats every 24 hours.

#### Application Modules

The `migasfree-play` user interface is organized into five functional modules:

1. **Application Catalog**: Allows browsing, installing, and uninstalling authorized applications with a single click.
2. **Device and Printer Catalog**: Allows browsing and installing available network and local printers.
3. **Tag Management**: Displays assigned tags and allows toggling self-service user tags.
4. **System Information**: Shows a comprehensive hardware, network, and operational summary of the machine.
5. **Trace Console and Logs**: Provides a real-time log viewer for troubleshooting.

### Troubleshooting and Diagnostics

Here is a quick guide to diagnosing and fixing the most common issues on your endpoints:

#### Client Tools Incident Resolution

| Symptom or Error                     | Probable Cause                                                                              | Corrective Action                                                                                                                      |
|--------------------------------------|---------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| Client mTLS Verification Failure     | Local certificate expired, corrupted, or revoked on the server, or local clock out of sync. | Check the machine’s NTP time first; if it is accurate, delete `/var/migasfree-client/mtls/` and run `sudo migasfree sync` to renew it. |
| Package Manager Lock Error           | Another package transaction was interrupted (e.g., stale `/var/lib/dpkg/lock`).             | Run `sudo dpkg --configure -a` or clear package locks before re-syncing.                                                               |
| `migasfree-agent` Disconnected       | DNS resolution failure or firewall blocking outbound HTTPS/WSS port 443.                    | Verify connectivity using `curl -v https://<SERVER_FQDN>/tunnels/` and check logs.                                                     |
| `migasfree-play` Shows Empty Catalog | No deployments assigned with user access level (**U**) for current machine attributes.      | Verify deployment attribute targeting and application publication settings in web console.                                             |

For advanced troubleshooting of certificates, queue traces, or network diagnostics in production, see Chapter 22.

### Summary (Client Environment)

The client triad translates what you define on the server into daily reality on every machine: `migasfree-client` applies packages, inventory, and printers in the background, `migasfree-agent` opens remote support without touching firewalls, and `migasfree-play` gives users a self-service catalog without administrator privileges.

Because most organizations also run Microsoft Windows workstations, in Chapter 17 (Windows Environment) you will see how to bring this same model to Windows without giving up packaging or a uniform hardware inventory.

## Windows Environment

> Simplicity is about subtracting the obvious and adding the meaningful.
> — John Maeda

In modern systems administration, heterogeneity is the norm, not the exception. Although migasfree grew up in the fertile soil of GNU/Linux distributions—leaning on the reliability of traditional package managers—real organizations live with hybrid fleets every day. Across companies, schools, and public agencies, Microsoft Windows workstations make up a large share of the inventory that you cannot leave stranded on disconnected tools or separate management silos.

Trying to govern a Windows environment under the clean, declarative principles of SCM is—let’s be honest—a tricky and often frustrating challenge. Microsoft’s world was never designed around UNIX’s predictable packaging model: every vendor ships its own installer format, silent install switches vary wildly, and the OS brings its own share of friction.

Even with those hurdles, migasfree does not leave Windows machines behind. In this chapter, you will see how to approach Microsoft Windows management realistically: which tools we built (such as `WPT` and the `lshw` emulator) to bridge the gap, how to structure packages, and which practical trade-offs help you keep control without losing your patience.

> **NOTE:** This chapter builds on the concepts from Chapter 16 (Client Environment). To avoid repeating ourselves, you will focus strictly on the adaptations, tools, and quirks specific to the Windows world.

### The Challenge

Managing Windows workstations poses substantial architectural challenges that differ radically from the UNIX experience:

1. **Historical Absence of a Unified System Package Manager**: While on Linux the operating system and applications share a dependency tree governed by APT, DNF, or Pacman, on Windows every vendor ships its own executable installer (MSI, InnoSetup, InstallShield, NSIS, or custom binaries). Although tools like Winget or Chocolatey have appeared, neither was built as an enterprise tool that groups machines by attributes, freezes versions in its own repositories, and audits out of the box what is installed on each workstation.
2. **Dependency Isolation and Conflicts**: Windows applications frequently bundle their own dynamic link libraries (DLLs) or require specific runtimes (such as exact Python interpreter versions or .NET Frameworks). Arbitrarily modifying global system variables like `%PATH%` can trigger cascading conflicts in pre-existing software.
3. **Divergence in Physical Hardware Inventory**: On GNU/Linux, hardware discovery relies on virtual filesystems (`/proc`, `/sys`) and well-established standard tools such as `lshw`, `lspci`, and `lsusb`. On Windows, by contrast, hardware collection is performed through the WMI (*Windows Management Instrumentation*) framework and CIM (*Common Information Model*) queries.

To bridge this divide without forcing administrators to maintain two disconnected platforms, the migasfree project developed two foundational components: [windows-package-tool](https://github.com/migasfree/windows-package-tool) (WPT) and [lshw-windows-emulator](https://github.com/migasfree/lshw-windows-emulator).

The following diagram summarizes how these bridges fit with the client triad and migasfree server services:

### Scope, limits, and coexistence

Before diving into technical details, let us set honest expectations: migasfree does not aim to compete head-to-head with native Microsoft platforms like **Active Directory (GPO)**, **Microsoft Intune**, or **MECM (SCCM)** in 100% Windows fleets that already rely on Entra ID or Autopilot. Likewise, in pure Windows environments focused purely on installer packaging, commercial solutions such as **WAPT** or **Chocolatey for Business** cover similar ground.

migasfree’s sweet spot on Windows is **hybrid fleets with a GNU/Linux core** that do not want to maintain two consoles and need a unified inventory, VPN-less remote RDP support, and controlled corporate app delivery. In that setup, migasfree **coexists** with native Microsoft tooling: you keep **AD/GPO** for domain policies, Registry, or BitLocker, and **WSUS / Windows Update for Business** for OS patching, while migasfree centralizes hardware/software inventory, remote support, and the application catalog.

You should accept five practical trade-offs before deploying `WPT` in production:

1. **No declarative OS or Registry management**: `WPT` wraps application installers; it does not replace WSUS/WUfB or enforce declarative Registry, firewall, or BitLocker policies (stuffing `.cmd` scripts to tweak Registry keys falls back to imperative, hard-to-revert scripting).
2. **Manual packaging overhead and auto-updaters**: each new `.exe` or `.msi` release requires updating and testing the package on the server. Also, apps with background self-updaters (Firefox, Chrome, Edge, VS Code) can update themselves and create drift between the version recorded by `WPT` and what is actually installed unless you disable auto-updates via policy.
3. **MSI exit codes and per-user installers**: on Windows a non-zero exit code is not always a failure (for example, MSI code `3010` means *success with reboot pending*), so your `install.cmd` scripts must account for it. Also distinguish per-machine installers from those installing under `%LOCALAPPDATA%` for a single user.
4. **No MGI/MCS bare-metal provisioning yet**: in the current release, MGI and MCS only build and clone GNU/Linux images, so Windows machines are onboarded in *brownfield* mode (Chapter 21) or on images built with MDT, WDS, or Autopilot.
5. **Printer management (`Manage_Devices`)**: automatic CUPS queue provisioning covered in Chapters 13 and 16 is built for GNU/Linux. On Windows it remains more practical to manage printers via print server and GPO, setting `Manage_Devices = False` in `migasfree.conf` where appropriate.

### Hardware

Hardware inventory gives you a complete, centralized view of every physical component across your fleet (CPUs, memory, storage, network interfaces, and peripherals). If the server received that data in mismatched formats per OS, keeping a uniform, auditable asset database would be impossible.

The [lshw-windows-emulator](https://github.com/migasfree/lshw-windows-emulator) package solves this problem: it is a Python emulator that interacts directly with the Windows WMI interface to gather comprehensive information on:

- **Motherboard and BIOS**: Manufacturer, model, serial number, and machine UUID.
- **Processor (CPU)**: Architecture (x86_64, ARM), core count, clock frequency, and instruction capabilities.
- **Physical Memory (RAM)**: Total capacity, populated slots, technology type, and speed.
- **Storage**: Local disks, unique drive serials, interface buses (NVMe, SATA), and partition schemes.
- **Network Adapters**: Physical interfaces, MAC addresses, and link status.
- **Graphics Controllers**: Integrated or discrete GPU, vendor, and video memory.

```powershell
# Invocación directa del emulador en una terminal de Windows
lshw -json
```

The emulator transforms WMI classes (such as `Win32_Processor`, `Win32_PhysicalMemory`, or `Win32_BaseBoard`) into a hierarchical JSON structure identical to what `lshw` outputs on any GNU/Linux distribution. That way, the migasfree backend processes and records Windows hardware under the exact same data model so you can audit your whole fleet under one pattern.

### WPT

[windows-package-tool](https://github.com/migasfree/windows-package-tool) (WPT) is the declarative, lightweight package manager developed specifically to bring Linux-like package management rigor to Microsoft Windows.

#### Isolated Virtual Environment Strategy

A key feature of WPT is its **Isolated Virtual Environment Strategy**. To prevent package conflicts and avoid altering system libraries, WPT enforces clean isolation:

1. **Isolation with venv**: When installing any package (for example, `migasfree-client`), WPT creates an isolated folder (a Python virtual environment) inside `%PROGRAMDATA%\wpt\packages\<package>\` and installs its ready-to-use dependencies there (Wheel `.whl` files that don’t need compiling). That way, no package steps on another’s libraries.
2. **Clean Registration in App Paths**: Instead of cluttering the global `%PATH%` environment variable, WPT registers main executables under the Windows Registry key `HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths` (App Paths). Thanks to this, commands like `migasfree`, `wpt`, or `migasfree-agent` can be invoked globally from any terminal without binary collisions.

#### WPT Installation and Suite Provisioning

Deploying migasfree on Windows follows a structured bootstrap workflow:

1. **Initial WPT bootstrap**: Windows does not ship **Python** out of the box, so first and foremost the client needs Python 3 available in `%PATH%` (baked into the base image or deployed via GPO). Next, [windows-package-tool](https://github.com/migasfree/windows-package-tool) is installed by downloading the `.tar.gz` archive from its [official GitHub Releases](https://github.com/migasfree/windows-package-tool/releases). After extracting the archive, the initial setup (bootstrap) runs by pointing the `WPT_INSTALL_DIR` environment variable to the target directory:

   ```bat
   tar -xf windows-package-tool_1.2.2_x64.tar.gz
   set WPT_INSTALL_DIR=C:\ProgramData\wpt\windows-package-tool
   python pms\install.py
   ```

   This script initializes the core package manager directories under `%PROGRAMDATA%\wpt\` and creates standard CLI aliases.

2. **Publishing the Suite on the Server**: Precompiled packages (`wpt`, `migasfree-client`, `migasfree-agent`, `migasfree-play`, and `lshw-windows-emulator`) are uploaded to a Windows project store.

   ```bash
   migasfree upload -f migasfree-client_5.0.0_x64.tar.gz -j Windows-11 -s base
   migasfree upload -f lshw-windows-emulator_1.0.0_x64.tar.gz -j Windows-11 -s base
   migasfree upload -f migasfree-agent_5.0.0_x64.tar.gz -j Windows-11 -s base
   migasfree upload -f migasfree-play_5.0.0_x64.tar.gz -j Windows-11 -s base
   ```

3. **Repository Configuration and Installation**: The client points its `sources.list` to the server and installs the full client suite with `wpt install migasfree-suite`.

   ```powershell
   # Configurar la fuente del repositorio (reemplazar <FQDN> y <PROYECTO>)
   Set-Content -Path "$env:PROGRAMDATA\wpt\sources.list" `
     -Value "https://<FQDN>/src/<PROYECTO>/REPOSITORIES/ migasfree"

   # Actualizar el catálogo e instalar los componentes
   wpt update
   wpt install migasfree-client lshw-windows-emulator migasfree-agent migasfree-play
   ```

#### Basic WPT Operations

The WPT manager provides a clean, familiar syntax inspired by APT and DNF:

```powershell
# Buscar paquetes disponibles en el catálogo
wpt search migasfree

# Listar paquetes instalados y su estado
wpt list

# Actualizar todos los paquetes del sistema
wpt upgrade

# Desinstalar un paquete
wpt remove paquete-obsoleto
```

### The Triad (Windows Environment)

The three client components introduced in the previous chapter operate natively on Windows workstations:

#### migasfree-client on Windows

The synchronization engine operates with the exact same convergence logic as on Linux:

- **Configuration**: `%PROGRAMDATA%\migasfree-client\migasfree.conf`.
- **mTLS Keystore**: `%PROGRAMDATA%\migasfree-client\mtls\` for certificates and keys.
- **Activity Log**: `%WINDIR%\temp\migasfree.log`.

To establish trust with the server in mTLS deployments, the server’s Root CA certificate must be installed in the Windows certificate store (`Cert:\LocalMachine\Root`).

```powershell
Import-Certificate -FilePath "C:\ruta\al\ca.crt" -CertStoreLocation Cert:\LocalMachine\Root
```

If your server uses an internal CA and you do not want to rely on `openssl` (which requires Git for Windows or OpenSSL installed on the machine), you can fetch the public certificate directly with native PowerShell (or copy `ca.crt` from an internal share/SYSVOL) and import it:

```powershell
# Descargar la CA pública desde el servidor e importarla usando solo PowerShell nativo
$fqdn = "<FQDN>"
$tcp = New-Object Net.Sockets.TcpClient($fqdn, 443)
$ssl = New-Object Net.Security.SslStream($tcp.GetStream(), $false, { $true })
$ssl.AuthenticateAsClient($fqdn)
$certBytes = $ssl.RemoteCertificate.Export([Security.Cryptography.X509Certificates.X509ContentType]::Cert)
[IO.File]::WriteAllBytes("$env:TEMP\migasfree-ca.crt", $certBytes)
$ssl.Dispose(); $tcp.Dispose()
Import-Certificate -FilePath "$env:TEMP\migasfree-ca.crt" -CertStoreLocation Cert:\LocalMachine\Root
```

##### Automatic or Manual mTLS Provisioning

On its first synchronization (`migasfree sync`), the client handles machine certificate provisioning automatically without you having to step in:

1. Requests an enrollment token from the Manager service identifying itself with its hardware CID.
2. Downloads its machine certificate in `.p12` (PKCS#12) format.
3. Extracts and installs PEM keys in `%PROGRAMDATA%\migasfree-client\mtls\`.

If you prefer manual server-side key generation, keys can be copied directly to the keystore folder.

```powershell
# Importación manual del paquete de certificados mTLS
migasfree import-mtls C:\ruta\certificado-equipo.tar
```

Unattended periodic synchronization is scheduled via **Windows Task Scheduler** (creating a scheduled task that periodically runs `migasfree sync`). During each cycle, the client automatically delegates physical inventory to lshw-windows-emulator and software transactions to WPT.

#### migasfree-agent: RDP and Service with NSSM

On Windows workstations, [migasfree-agent](https://github.com/migasfree/migasfree-agent) adds native support for remote sessions via RDP (*Remote Desktop Protocol*), in addition to VNC.

To keep the agent running reliably in the background as a system service (the equivalent of `systemd` on Linux), it is registered using [NSSM](https://nssm.cc/) (NSSM, *Non-Sucking Service Manager*), whose `nssm.exe` binary you should download from its official website or bundle with your base tools:

```powershell
# Registrar e iniciar migasfree-agent como servicio de sistema en Windows
nssm install migasfree-agent "C:\ProgramData\wpt\packages\migasfree-agent\data\migasfree-agent.exe"
nssm start migasfree-agent
```

> **NOTE:** Keep in mind that NSSM has not had frequent releases for years and some corporate EDR tools may flag it as a non-standard utility. If your security policies restrict it, you can wrap `migasfree-agent.exe` with actively maintained alternatives like **WinSW** or Windows’ native service controller.

#### migasfree-play: Catalog Integrated into the Start Menu

[migasfree-play](https://github.com/migasfree/migasfree-play) is installed on the workstation with a Start Menu shortcut. To let standard users install self-service apps (**U** level) without UAC prompts or admin credentials, `migasfree-play` does not run the installer in the user’s session: it delegates the request to `migasfree-client` running under elevated system privileges (`SYSTEM` via scheduled task or service), which invokes WPT cleanly in the background.

### Hands-on Case Study (Windows Environment)

Let’s package and deploy a corporate web browser following WPT conventions:

#### Package Structure

A WPT package is organized into two primary directories: `pms/` (metadata and install scripts) and `data/` (application payload files):

```text
firefox-esr/
├── pms/
│   ├── metadata.json
│   ├── install.cmd
│   └── remove.cmd
└── data/
    ├── Firefox-Setup.exe
    └── config.ini
```

File `pms/metadata.json`:

```json
{
  "name": "firefox-esr",
  "version": "128.3.0",
  "description": "Navegador web Mozilla Firefox ESR corporativo",
  "maintainer": "Administrador <admin@tuorganizacion.com>",
  "specification": "1.0.0",
  "homepage": "https://www.mozilla.org"
}
```

Unattended Installation Script (`pms/install.cmd`):

```bat
@echo off
"%~dp0..\data\Firefox-Setup.exe" -ms /INI="%~dp0..\data\config.ini"
exit /b %ERRORLEVEL%
```

Uninstallation Script (`pms/remove.cmd`):

```bat
@echo off
if exist "%ProgramFiles%\Mozilla Firefox\uninstall\helper.exe" (
    "%ProgramFiles%\Mozilla Firefox\uninstall\helper.exe" /S
)
exit /b 0
```

> **WARNING:** **Always test silent flags in a clean VM**: on Windows, vendors silently change flags like `/S`, `/quiet`, or `/qn` across releases, or leave an invisible modal dialog hanging forever. Testing `install.cmd` and `remove.cmd` in a virtual machine before uploading saves you from stalled deployments in production.

#### Building, Publishing, and Deploying

1. **Build the Package with WPT**: Run the `build` subcommand inside the package directory:

   ```powershell
   wpt build .\firefox-esr\
   ```

   WPT validates metadata and generates the archive `firefox-esr-128.0-win64.wpt`.

2. **Upload to Server**: Upload the package to the Windows project store via `migasfree upload`.

   ```bash
   migasfree upload -f firefox-esr_128.3.0_x64.tar.gz -j Windows-11 -s almacén
   ```

3. **Console Assignment**: Under *Deployments*, map `firefox-esr` to target Windows attributes.
4. **Automatic convergence**: On the machine’s next synchronization, `migasfree-client` calls WPT to download the package, run `install.cmd` silently, and record the software state.

### Troubleshooting

When managing Windows endpoints, you will run into very specific errors worth keeping close at hand:

#### Common Incident Diagnostics on Windows Clients

| Symptom or Error                    | Probable Cause                                                              | Corrective Action                                                                                                                       |
|-------------------------------------|-----------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| `TLSV1_ALERT_UNKNOWN_CA`            | The server’s Root CA is not installed in the Windows trusted root store.    | Import certificate `ca.crt` into `Cert:\LocalMachine\Root` using PowerShell.                                                            |
| Error `404 Not Found` during sync   | Local cryptographic keys are out of sync with server records.               | Delete `%PROGRAMDATA%\migasfree-client\mtls` and force a new synchronization.                                                           |
| `403 Forbidden` on agent connection | Invalid or revoked computer mTLS certificate, or Windows clock out of sync. | Check the Windows NTP time first; if it is accurate, delete `%PROGRAMDATA%\migasfree-client\mtls` and run `migasfree sync` to renew it. |
| `wpt search` returns no packages    | The repository URL in `sources.list` is incorrect or unreachable.           | Verify `%PROGRAMDATA%\wpt\sources.list` and check HTTP connectivity.                                                                    |

For advanced server, TLS, and job-queue troubleshooting procedures, see Chapter 22.

#### Reference Paths on Windows Systems

- **WPT Base Directory**: `%PROGRAMDATA%\wpt\`
- **Repository Sources**: `%PROGRAMDATA%\wpt\sources.list`
- **Client Configuration**: `%PROGRAMDATA%\migasfree-client\migasfree.conf`
- **Machine mTLS Keystore**: `%PROGRAMDATA%\migasfree-client\mtls\`
- **Synchronization Log**: `%WINDIR%\temp\migasfree.log`
- **Package Manager Log**: `%TEMP%\wpt.log`

### Summary (Windows Environment)

With `lshw-windows-emulator` translating WMI into the same format as Linux, `WPT` isolating each package in its own `venv` without cluttering `%PATH%`, and migasfree-agent alongside migasfree-play running on the workstation, you manage Windows machines under the exact same rules, stores, and audits as your GNU/Linux fleet.

With both Linux and Windows clients under control, in Chapter 18 (MCS) you will see how to roll out the golden images you defined with MGI onto real hardware at scale.

## MCS

> > Everything should be made as simple as possible, but not simpler.
> > — Albert Einstein.

In Chapter 15 (Master Images), you defined and built the base OS on the server. Yet a master image is nothing until it lands on real workstations. That is the job of **MCS** (*migasfree Clone System*): a lightweight *live* system that you boot directly on the target machine to deploy images in bulk—unattended, reproducible, and with no prior OS required.

In the migasfree architecture, MCS is the piece that works **out in the field**: while MGI defines the base system in the console, MCS writes it onto real disks. Together with the client triad (Chapter 16) and heterogeneous Windows management (Chapter 17), it completes the operational side of this block: moving from server theory and console modeling to physical system deployment.

In this chapter, you will see how to prepare the boot medium, what options its text menu (TUI) offers, how partition layouts are applied to disk, and when each cloning mode makes the most sense.

> **NOTE:** **The foundation is already set**: In Chapter 6 (Provisioning) you carried out a complete hands-on lab with MCS (network cloning, *promoted* filter, and `/home` preservation). In this chapter we take that practice as given and focus on the technical details of the tool and its cloning modes.

### Overview (MCS)

MCS is a *live* distribution based on **Alpine Linux**, designed for unattended cloning in both **BIOS** and **UEFI** environments. For the field technician, selecting the project is enough: on boot it loads network drivers (virtio, e1000, r8169…), requests an IP via DHCP, checks connectivity with the server, and if using HTTPS imports the corporate CA to download images without warnings. Once imaging completes, the machine reboots, registers in migasfree, and comes under continuous management by the client Triad.

### Boot Medium

MCS is distributed as a pre-configured ISO image containing default server connection settings.

#### Medium Structure

The boot medium uses a **GPT** partition table supporting both modern UEFI and legacy BIOS systems:

- **MCS_EFI**: EFI System Partition (*ESP*) loaded by UEFI firmware.
- **BIOS Boot**: Boot partition for GRUB on legacy BIOS / GPT systems.
- **MCS_ROOT**: The root filesystem of the Alpine Linux live environment loaded into RAM.
- **MCS_DATA**: Persistent data partition used to store downloaded local images, Wi-Fi credentials, and runtime settings.

In `MCS_DATA` resides the runtime configuration file `mcs.conf`, which can be modified directly from the TUI.

#### Obtaining and Preparing the USB Drive

The ISO image (`mcs-<version>.iso`) is published at `https://<FQDN_SERVER>/pool/mcs/`. Write it to a USB stick of at least 4 GB (32 GB if you will store local images) as shown in Chapter 6 (Provisioning); if using Rufus, select **DD Image** mode so MCS automatically expands `MCS_DATA` to use all free space on first boot.

### User Interface

When booting the target computer from USB you will enter MCS’s text user interface (TUI):

#### Main options of the MCS interface

| Option            | Operational role                                                                                                                                                                                                                  |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Network Clone** | Streams and writes the MGI image straight to disk over HTTP (`wget | dd`, Turbo Clone technique). Recommended over Gigabit or PXE networks to always deploy the latest published release. |
| **Local Clone**   | Clones an image previously saved on `MCS_DATA` for *offline* deployments or sites with slow WAN links.                                                                                                                            |
| **Local Images**  | Lists, downloads, or deletes images stored in the persistent `MCS_DATA` partition.                                                                                                                                                |
| **Settings**      | Configures server URL/IP, keyboard layout, SHA-256 verification, and the **Promoted** filter (`true` shows only stable images; set it to `false` to test unpromoted builds).                                                      |

> **TIP:** **A 32 GB USB drive in your backpack**: carrying a USB stick preloaded from **Local Images** solves deployments at rural sites with no PXE boot or fast WAN link.

### Cloning

Cloning a master image onto a computer is executed through three sequential stages:

#### Partition Scheme

The destination disk scheme is defined by each project’s `partition.yml` file, the same one you modeled in Chapter 15 when creating the MGI Configuration. MCS retrieves it from the server during network cloning or from `MCS_DATA` in local cloning, describing each partition by number, name, size, filesystem, and mount point. A typical desktop scheme is:

```yaml
partitions:
  - number: 1
    name: EFI
    size: 512
    filesystem: vfat
    mount: /boot/efi
  - number: 2
    name: SYSTEM
    size: 20480
    filesystem: ext4
    mount: /
  - number: 3
    name: HOME
    size: 0
    filesystem: ext4
    mount: /home
```

Three core rules govern this scheme:

- **Decoupling `SYSTEM` and `HOME`**: The base OS partition (`SYSTEM`) is isolated from user data (`HOME` or `DATA`).
- **Structural Naming**: Structural partitions (`BOOT`, `SYSTEM`, `HOME`, `SWAP`) allow MCS to apply intelligent preservation logic.
- **Dynamic Sizing**: A partition size of `0` instructs MCS to allocate all remaining unallocated disk space dynamically to that partition.

Furthermore, MCS automatically generates the target system’s `/etc/fstab` with exact filesystem UUIDs.

#### User Data Preservation

Immediately before partitioning, MCS analyzes the target disk layout and checks if a valid `HOME` partition already exists:

- **Yes**: Only the operating system partition (`SYSTEM`) is overwritten; the user data partition (`HOME`) is preserved untouched.
- **No**: The entire disk is wiped, partitioned, and formatted from scratch.

For safety, if the destination disk is brand new or has an incompatible layout, MCS enforces a clean installation.

> **NOTE:** **Centralized Administrator Security Check**: When preserving user data, MCS verifies that the user with UID `1000` on the target disk is the organization’s centralized administrator (labeled `MIGASFREE-ADMIN`). If UID `1000` belongs to a standard local user, cloning is **aborted immediately** and an error is displayed; the administrator must change that UID before retrying. Additionally, when migrating between MGIs with different administrator usernames (for example, from `admin` to `senior`), MCS removes the old administrator’s account, groups, and `/home` directory, and creates and initializes the new one from `/etc/skel` owned by `1000:1000`.

#### Writing the Image

MCS reads `.raw` partitions directly and writes them to the target disk with `dd` on the fly: it doesn’t need to download a huge temporary file locally first, mount virtual disks over the network (NBD, *Network Block Device*), or copy file by file.

- **Over the Network**: The machine downloads compressed partition blocks in a continuous stream directly to disk.
- **From USB**: MCS streams partition blocks directly from the `MCS_DATA` filesystem to the local disk.

Because `.raw` images are stored shrunk to their minimum size and expanded to the full partition size at destination, imaging completes in minutes.

Block-level streaming guarantees a bit-by-bit identical copy of the verified Golden Image.

#### Provisioning script and tag injection

To keep cloning 100% unattended, MCS reads the `# --- MCS Variables ---` block from `provision.sh.j2` (Chapter 15) before touching the disk and collects the parameters in the TUI. After writing and resizing partitions, it renders that template with Jinja2 and runs it inside a *chroot* on the cloned root filesystem (hostname, `/etc/hosts`, and SSH host-key regeneration).

Next, it reads `/etc/migasfree-golden-image.json` to complete two closing tasks before rebooting: reporting the flavor tags to the server (`migasfree tags --communicate`) so the machine inherits its directives from first boot, and recording the exact deployment timestamp in that identity file.

#### Repository Integration

Master images compiled and published with MGI reside in the server’s public pool under `/pool/mgi/<template>/<release>/`.

```text
https://<FQDN_SERVIDOR>/pool/mgi/<NOMBRE_MGI>/
├── partition.yml        # Esquema de particiones (obligatorio)
├── provision.sh.j2      # Script de aprovisionamiento renderizado por MCS
├── checksums.sha256     # Sumas SHA-256 de integridad
├── SYSTEM.raw           # Imagen de la partición del sistema
└── HOME.raw             # Imagen de la partición de datos
```

At the root of the pool, the `catalog.json` manifest indexes all available configurations, flavours, releases, and partition checksums.

```json
[
  {"name": "fwm", "enabled": true,  "description": "Fun with migasfree"},
  {"name": "debian-13-server", "enabled": true, "description": "Debian 13 Server"},
  {"name": "centos-7", "enabled": false, "description": "CentOS 7 (discontinuado)"}
]
```

SHA-256 cryptographic checksums are verified before writing blocks to guarantee data integrity.

### Summary (MCS)

With **MCS** you write the golden images defined on the server straight to disk: boot BIOS or UEFI from a tiny Alpine Linux USB stick, clone over the network or locally while keeping `/home` intact during reinstalls, and leave the machine renamed and registered without touching the keyboard again.

That wraps up **Part III (Administration)**. In **Part IV (Production)** you will start by looking at the real picture of your fleet in Chapter 19 (Data) before sizing, protecting, and monitoring migasfree in production.

## IV. Production

Reaching production represents the true test of maturity for any systems management platform. A real corporate environment subjects the infrastructure to stresses that rarely manifest in a laboratory: thousands of workstations synchronizing simultaneously at the start of the workday, unexpected node failures, saturation of WAN links in remote offices, and the unavoidable requirement to maintain business continuity without interruption.

In this **Part IV**, we step into your shoes as a systems architect and operator to walk through the principles, architectures, and procedures that keep migasfree reliable, scalable, and secure in the real world.

Throughout the next four chapters we will explore:

- **Chapter 19 (Data)**: You will start by seeing the real picture of your fleet before sizing or touching infrastructure: master inventory, software comparator, package history, error and fault log, alert center, and visual maps that group machines with similar problems or configurations (**TDA**).
- **Chapter 20 (High Availability)**: You will learn how to size resources according to your fleet size, save bandwidth at remote sites with local caches, and set up multiple nodes in Docker Swarm with NFS storage. You will also configure high-availability PostgreSQL with Pgpool-II to balance reads, keep two nodes from believing they are primary at the same time (*split-brain*), and reattach failed replicas without manual intervention. Finally, you will harden daily security: Formulas and Faults as `root`, mTLS certificate revocation, GPG keys, and secret rotation.
- **Chapter 21 (Operations)**: You will discover how to take reliable backups of PostgreSQL, Redis, and NFS, and how to restore service step by step if something goes seriously wrong (*Disaster Recovery*). You will also learn how to upgrade migasfree in rolling blocks without cutting off service to workstations, migrate from migasfree v4 automatically, and bring computers already in production onto the platform without interrupting users’ work.
- **Chapter 22 (Observability)**: You will master the preventive zero-alerts philosophy, the operational consoles panel (`/status`), real-time log inspection, AI-assisted diagnosis (MCP server), and debugging and certificate verification tools on client workstations.

Get ready to turn your migasfree server into a solid, fault-tolerant infrastructure built to manage fleets of any scale.

## Data

> > In God we trust; all others must bring data.
> > — W. Edwards Deming.

After building the server infrastructure, modeling configuration, and deploying workstations in Part III, you open **Part IV (Production)** by stepping into migasfree’s central observatory: the **Data** module.

Managing thousands of computers spread across multiple sites is impossible in the dark; you need **complete, continuous, real-time visibility** into the state of your fleet:

- What exact hardware does each workstation have?
- Which computers have not synchronized for weeks or exhibit operational anomalies?
- Who is logged into each workstation and which department does it belong to?
- What version of each package is installed on which machines, and when was it installed or uninstalled?
- Which incidents or proactive faults need immediate attention from your support team?

The **Data** module is migasfree’s hub for information, auditing, and continuous inventory. It does not store theoretical guesses: it captures the real-world state each machine reports on every synchronization.

In this chapter, you are going to walk through each of its sections:

- The central inventory of **Computers** and its advanced views (hardware introspection, event maps, sync simulators, and barcode asset tags).
- Hardware replacement and decommissioning workflows via **Computer Replacement**.
- Software divergence analysis with the **Software Comparator**.
- **Historical census and classification**: package history, users, attributes, and tags.
- **Traceability and operational logs**: synchronizations, errors, faults, status logs, migrations, messages, and notifications.
- Geometric exploration and 3D fleet mapping with **Topological Data Analysis** (TDA).

### Overview (Data)

In migasfree, it pays to keep a sharp line between two kinds of information:

1. **Configuration Data (Declarative rules)**: What you *want* to happen across the fleet (formulas, projects, release policies, deployments, schedules).
2. **Operational Data (Actual state and inventory)**: What *actually happens* on workstations (hardware inventory, real IP addresses, formula outputs, sync errors, installed packages, and user logins).

During each periodic synchronization, the migasfree client collects local telemetry and submits it to the server, updating the Data module tables in real time.

Your daily operational target should be **keeping the system at 0 alerts**, making sure no unacknowledged faults, unexpected errors, or orphan resources pile up.

#### The System Alert Center

The alert center (accessible via the bell icon in the web console top navigation bar) acts as an early warning radar for the platform:

1. **Unchecked errors**: Technical exceptions or packaging failures reported by clients during synchronization. Once you review them, you mark them as checked.
2. **Unchecked Faults**: Preventive anomalies detected by diagnostic formulas (e.g., low disk space, SMART disk warnings, failed backups).
3. **Unchecked Notifications**: Important administrative events generated by the server.
4. **Orphan Packages**: Packages uploaded to stores not currently assigned to any active deployment.
5. **Synchronizing Computers**: Endpoints actively communicating with the server right now.
6. **Delayed Computers**: Workstations exceeding their maximum allowed synchronization interval.
7. **Repository Generation**: Notifies if repository metadata indexers are running or pending rebuild.
8. **Active Staged Deployments**: Displays temporary rollout deployments currently executing modular schedule phases.
9. **Completed Staged Deployments**: Alerts to deployments that have reached 100% of the fleet and are ready for consolidation.

### Computers

Navigation: `Data > Computers`

The **Computers** view is the master inventory of all workstations and servers governed by migasfree.

Each registered computer has an exhaustive technical record combining hardware specifications, network parameters, and software status.

#### Main Fields

##### Master computer record in Data > Computers

| Field                                                                | Recorded Information                                                                                                                                                                            |
|----------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Identity (`CID`, `UUID`, `Name`, `FQDN`)** | Permanent primary key `CID`, BIOS/UEFI `UUID` (or deterministic MAC-based fallback if null), *hostname*/`Computer_Name`, and full DNS name.                                                     |
| **Project, Status, and Type**                                        | Assigned distribution, operational status (**Assigned**, **Reserved**, **Unknown**, **In Repair**, **Available**, or **Decommissioned**), and **Physical (P)** or **Virtual (V)** machine type. |
| **Network and Base Hardware**                                        | Local IP and **Forwarded IP** (useful to identify a VM’s host), MAC addresses, CPU, total RAM in bytes, storage capacity, and disk count.                                                       |
| **Synchronization Context**                                          | Graphical session user, manual **Tags**, dynamic **Attributes**, and timestamps (`created_at`, `updated_at`, `sync_start_date`, `sync_end_date`).                                               |

#### Lifecycle and Computer States

migasfree structures the six operational lifecycle states into two main categories:

| Category                   | State              | Operational Meaning and Behavior                                                    |
|----------------------------|--------------------|-------------------------------------------------------------------------------------|
| **ACTIVE: Productive**     | **Assigned**       | In normal production use. Receives all assigned deployments, updates, and policies. |
| **ACTIVE: Productive**     | **Reserved**       | Active production machine reserved for testing, events, or standby loaner pools.    |
| **ACTIVE: Productive**     | **Unknown**        | Newly registered machine awaiting administrative review and tag assignment.         |
| **ACTIVE: Non-Productive** | **Available**      | In storage/warehouse, unassigned, ready to be issued to a user or department.       |
| **ACTIVE: Non-Productive** | **Under Repair**   | Temporarily removed from service due to technical hardware failure.                 |
| **DECOMMISSIONED**         | **Decommissioned** | Permanently retired from service due to obsolescence, disposal, or loss.            |

> **NOTE:** **Automatic Security Cleanup upon State Change:**

When a computer transitions to **Available** or **Decommissioned**, the server runs an automatic preventive cleanup: it unlinks all its tags and removes any direct assignment of its **CID** in Deployments, Attribute Sets, Logical Devices, Fault Definitions, Policies, and Schedules.

This prevents confidential department settings or printer queues from leaking when a machine is reassigned to another user.

#### Advanced Computer Views

Inside the detail view of any computer, the console provides specialized operational panels:

1. **Hardware Inventory**: Structured hardware tree generated by `lshw` introspection.
2. **Events and Timeline**: Chronological log and visual activity calendar showing sync frequency and uptime patterns.
3. **Sync Simulator**: Interactive tool calculating which deployments, packages, and printers match the machine without running a physical sync.
4. **Remote Access and Remote Sync**: Launches on-demand SSH, VNC, RDP tunnels, or triggers background synchronizations via `migasfree-agent`.
5. **Asset Tag Barcode Generator**: Generates printable physical barcode asset tags containing CID, serial numbers, and QR codes.

### Computer Replacement

Navigation: `Data > Computer Replacement`

When a computer suffers a catastrophic motherboard failure or is upgraded to a more powerful model, the new chassis presents a distinct UUID and MAC address.

If it were registered as a new machine, the permanent CID identifier, synchronization history, assigned tags, and custom logical associations would be lost.

The **Computer Replacement** tool solves this problem through an atomic and symmetric migration:

1. You take a spare computer in *Available* status from storage and hand it to the user.
2. The computer boots up and performs its first synchronization on the network to register its hardware.
3. From the **Computer Replacement** view, you select the **Source Computer** (the faulty machine being retired) and the **Target Computer** (the replacement machine).
4. Upon clicking the **Replace** button, the server executes a symmetric atomic swap:
   - Transfers the **CID** identifier, tags, default logical device, and all deployment relationships, policies, and sets associated with the old machine to the new chassis.
   - Swaps the operational state (*status*) between both computers (the new chassis immediately transitions to *Assigned* and the defective chassis to *Available*).
   - Finally, you edit the faulty machine to change its status to *In repair* or *Unsubscribed*.

Upon its next synchronization, the new machine assumes the complete identity of the replaced workstation, receiving all corresponding software and configuration without requiring relabeling or additional manual tasks.

### Software Comparator

Navigation: `Data > Software Comparator`

The **Software Comparator** is a forensic analysis tool allowing administrators to compare installed software packages across multiple machines side by side.

Selecting two or more computers displays a comparative software matrix highlighting:

- Common installed packages and their exact version parity.
- Packages present on one machine but absent on others.
- Version discrepancies between computers belonging to the same project.

This tool lets you verify compliance with security and standardization baselines across your organization in seconds.

> **TIP:** **Catch drift before it drives you crazy**: when one classroom PC starts acting up “for no reason” while twenty others behave fine, compare it here against a healthy twin. Within ten seconds you spot if someone installed a package by hand or left a library half-configured.

### Historical Census and Classification

Beyond each computer’s live card, the **Data** module maintains four cross-cutting census views to audit what software was installed, who uses each machine, and how the fleet is grouped:

#### Census and history views in Data

| View                                           | Content and Operational Use                                                                                                                                                                                                                              |
|------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Package History** (*Data > Package History*) | Global ledger of every installation, upgrade, or purge (`Computer`, `Package`, `Project`, `install_date`, and `uninstall_date`; an empty uninstall date means it is still installed). Lets you spot vulnerable versions or exact change dates instantly. |
| **Users** (*Data > Users*)                     | Census of **end users** (local, Active Directory, or OpenLDAP—distinct from platform administrators in Chapter 12) reported on every sync with their *login* and full name.                                                |
| **Attributes** (*Data > Attributes*)           | Consolidated list of formula-computed values (`Formula`, `Prefix` e.g. `# NET`, `Value` e.g. `10.0.2.0/24`) with computer counts and click-through filtering. Supports **geographic coordinates** to project subnets or sites onto the map.              |
| **Tags** (*Data > Tags*)                       | Census of manual administrative tags linked to a **Category** (Chapter 12, e.g., `FLAVOURS`/`LXDE` or `SITES`/`AULA-3`) and their computers, also geolocatable via latitude and longitude.                                 |

### Traceability and Operational Logs

To audit incidents, real-time activity, and lifecycle transitions, seven views capture every event emitted by clients and the server:

#### Activity, fault, and traceability views in Data

| View                                             | Purpose and Key Rules                                                                                                                                                                                                                                                                                                                   |
|--------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Synchronizations** (*Data > Synchronizations*) | Log of every client connection (triggered by `migasfree-play` on login and every 24h, or forced with `migasfree sync`), showing start, end/duration, user, project, PMS status, and client version. If a computer exceeds `MIGASFREE_SECONDS_MESSAGE_ALERT` without checking in, it is automatically flagged as a **Delayed computer**. |
| **Errors** (*Data > Errors*)                     | Technical communication or package-manager exceptions with full stack traces. Checking **Checked?** removes the entry from the Alert Center.                                                                                                                                                                                            |
| **Faults** (*Data > Faults*)                     | Proactive anomalies detected by a *Fault Definition* (Chapter 12, e.g., `Low Available Space On System Partition`) including the script’s diagnostic message and suggested fix; cleared by checking **Checked?**.                                                                                         |
| **Status Logs** (*Data > Status Logs*)           | Chronological audit log of lifecycle transitions (*Status Log*: date, computer, and new status from *Assigned* through *Decommissioned*).                                                                                                                                                                                               |
| **Migrations** (*Data > Migrations*)             | Automatic history of project changes or OS version upgrades detected during synchronization.                                                                                                                                                                                                                                            |
| **Messages** (*Data > Messages*)                 | Live progress of each synchronization in flight (formulas, faults, repositories, and packages phases); upon clean completion, the client sends an empty message.                                                                                                                                                                        |
| **Notifications** (*Data > Notifications*)       | Server-generated alerts (e.g., `Repository metadata for deployment [Obsidian] in project [FWM] created` or auto-registrations) counted in the Alert Center until marked **Checked**.                                                                                                                                                    |

### TDA

In organizations with hundreds or thousands of endpoints, classic tabular inventory has an obvious limitation: it answers precisely what a specific computer has, but is unable to show the **overall shape of the fleet**. Statistical averages (such as average RAM percentage or monthly failure rates) are like the flat shadow of a building: they cast a uniform silhouette, but conceal volumes, corners, and structural defects.

To go beyond averages and give you a real big-picture view, migasfree includes **Topological Data Analysis** (TDA). Without having to sift through thousands of table rows, this tool automatically groups your computers by how similar they are and draws an **interactive 3D map**: at a glance, you see blocks of identical machines, those starting to drift from the baseline, and isolated edge cases.

#### The Shared Zeros Bias

If you try to measure how similar two computers are by comparing the full repository package list with a classic mathematical formula (such as Euclidean distance), you fall into a trap called the **shared zeros bias**.

If a corporate catalog contains 10,000 packages and two computers only have 40 distinct applications installed, Euclidean distance will conclude that both machines are 99% identical, simply because both share the absence of the remaining 9,920 packages in the repository.

The migasfree TDA engine resolves this mathematical trap using the Jaccard distance:

$$
d_J(A, B) = 1 - \frac{|A \cap B|}{|A \cup B|}
$$

The Jaccard metric completely ignores shared absences and exclusively evaluates actual coincidence across the software and attributes effectively present on each machine.

#### The Mapper Algorithm in Three Steps

Under the hood, the `tda` service uses the Mapper algorithm to turn thousands of data points from each machine into a simple map of balls and lines (a graph) in three steps:

1. **Choose the view criterion (Lens)**: first, you decide what you want to put under the spotlight—for example, error rate or hardware power—and the system orders your computers by that criterion (lens).
2. **Split into overlapping intervals**: that result is divided into slices that slightly overlap one another (typically by 30%), so you do not cut off machines sitting halfway between two groups.
3. **Cluster and connect**: within each slice, the DBSCAN algorithm groups similar computers into the same ball (**node**). If a machine appears in two overlapping slices at once, the system draws a line (**edge**) connecting both nodes.

The result is a **topological graph** that models the fleet:

- Each **node** represents a homogeneous set of machines with similar characteristics.
- The **node size** reflects the volume of grouped computers.
- Each **edge** connects clusters that share machines within the overlap zone.
- **Flares** reveal endpoints that progressively diverge from the corporate norm (software drifts or local configurations).
- **Isolated nodes** highlight unique anomalies or atypical configurations (*hardware unicorns*).

#### Three-Dimensional Navigation and Detail Panel

Access to the cartography is available from the central console `https://<FQDN>/status` by clicking on **TDA**, or by navigating directly to `https://<FQDN>/tda/dashboard`.

The dashboard renders the graph on an interactive 3D canvas accelerated by WebGL (using *3d-force-graph*), allowing you to orbit, rotate with the mouse, and zoom in:

- **Continuous Semantic Coloring**: Nodes dynamically tint using a color scale (green $to$ amber $to$ red) based on the severity of the active metric (such as failure count or synchronization duration).
- **Foreground Distinctive Labels**: A label projects beneath each node displaying its most distinctive trait or the mean value of its primary metric, identifying cluster characteristics without opening it.
- **Inspection Panel**: Clicking on any node opens a slide-over panel detailing the cluster composition:
  - Exact count of grouped machines.
  - Averages for hardware, errors, faults, and synchronization times.
  - **Grouping reason (\*lift\*)**: points out what those machines have in common compared to the rest of the fleet and how strongly they stand out (for example, *98% belong to “Floor-2-North”, a trait 4.8 times more frequent here than across the fleet average*).
  - Distribution across projects and lifecycle states.
  - List of identifiers (CID) with direct links to the computer detail page in the web console, facilitating immediate remediation.

#### Custom Maps

Beyond built-in factory maps, migasfree allows defining custom maps from the configuration panel at `/tda/settings`.

Each map is stored self-contained inside a folder on the shared volume (`/tda/lenses/<name>/`) using a declarative JSON descriptor. Inside it, you can configure:

- **Projection strategy**: choose how to lay out the map depending on what you want to investigate: using a single metric (`single_metric`), crossing two metrics on the X and Y axes (`metric_pair`), automatically summarizing many numeric variables at once (`PCA`), or grouping machines by software and attribute similarity (`mds_jaccard`, ideal when each computer only holds a small fraction of the full catalog).
- **Scope Filters**: Restricting computation to computers belonging to one or more *scopes* of the authenticated user, allowing departmental administrators to generate topological maps scoped to their branches or faculties.
- **Attribute Selection**: Filtering formula prefixes (`formula_prefix_ids`) to incorporate only relevant organizational dimensions and remove noise from the analysis.
- **On-Demand Selective Recalculation**: Ability to recompute a specific map in the background without waiting for the scheduled window in `TDA_SCHEDULE`.

### Summary (Data)

With live inventory, computer replacement, the software comparator, error and fault alerts, and **TDA** visual maps, you have a true X-ray of your fleet before touching a single server setting.

In Chapter 20 (High Availability) you will see how to size resources, distribute load with Docker Swarm, and protect PostgreSQL with Pgpool-II so you can run in production with headroom.

## High Availability

> > Everything fails, all the time.
> > — Werner Vogels, Amazon CTO.

In Chapters 9 and 10 you saw how the server’s internal components work, and in Chapter 19 (Data) you learned how to measure the real pulse of your fleet before making capacity decisions. Taking the leap to production now forces you to answer concrete engineering questions:

- How much CPU and RAM memory does the server require to manage 2,000, 10,000, or 50,000 computers?
- How should network and storage architectures be designed so that a single hardware failure does not interrupt service?
- How do you keep PostgreSQL from choking when thousands of machines sync at the same time?
- How do we isolate internal services to meet enterprise cybersecurity standards?

In this chapter, you will see how to size your infrastructure, which Docker Swarm topology to pick, how to provide database high availability with Pgpool-II, and which threat model plus perimeter and operational security controls you need to run migasfree peacefully in production.

### Sizing

Capacity planning for a migasfree cluster depends primarily on three operational variables:

1. **Fleet Size**: Total number of computers registered in the system.
2. **Synchronization Concurrency**: Number of workstations contacting the server within the same time window (typically concentrated at the start of the workday or school morning).
3. **Package Volume and MGI Builds**: Frequency of PMS repository index generation and Master Image build jobs.

> **TIP:** **The Monday 8:15 AM storm**: in many fleets, daily average traffic is misleading. Everything glides along smoothly until, right after a long holiday weekend, thousands of machines boot between 08:00 and 08:30 and hit the API, PostgreSQL, and WAN links all at once. Always size for that morning spike, never for the 3:00 PM average.

#### Indicative Capacity Sizing Profiles

Because concurrency patterns and software volume vary across organizations, the following table provides **theoretical guidelines** as a starting reference for infrastructure planning:

| Fleet Profile                                 | Swarm Nodes          | Resources per Node                              | Storage & DB Strategy                                                         |
|-----------------------------------------------|----------------------|-------------------------------------------------|-------------------------------------------------------------------------------|
| **Small / Medium** (< 5,000 computers)        | 1 node (Single-node) | 4 vCPU, 16 GB RAM, 500 GB–1 TB NVMe (OS + data) | Local storage (`local`) and direct internal DB (`database`).                  |
| **Medium / Large** (5,000 – 25,000)           | 3 nodes (Cluster)    | 8 vCPUs, 32 GB RAM, 250 GB local NVMe           | Shared NFS storage (≥ 2–4 TB) and High Availability DB (`pgpool`).            |
| **Enterprise / Massive** (> 25,000 computers) | 5 nodes (Cluster)    | 8 vCPUs, 32 GB RAM, 250 GB local NVMe           | Redundant SAN/NFS array (≥ 2–4 TB) and dedicated or Cloud PostgreSQL cluster. |

#### Illustrative reference scenarios

The table above sets a general starting point, but in practice no two fleets behave identically. The following two boxes present **illustrative reference scenarios**—indicative orders of magnitude to ground sizing decisions, rather than telemetry from a specific institution—; once running, always tune resources based on the real metrics observed in your environment (Chapter 22).

> **NOTE:** **Illustrative Scenario A: medium organization (~3,000 workstations across 15 sites)**

- **Infrastructure**: 1 virtualized node with hypervisor HA (4 vCPU, 16 GB RAM, 1 TB local NVMe) for maximum simplicity, or 1 *Manager* and 2 lightweight *Workers* (4 vCPU and 8 GB RAM per node) over NFS if you need to perform maintenance without interrupting service.
- **Concurrency and network**: morning peak between 08:00 and 09:00 (~2,200 syncs in 60 minutes, averaging ~35–40 per minute with brief bursts). Heavy deployments (> 100 MB) staggered with schedules (`2 weeks (by MID)`) and an `apt-cacher-ng` cache at the 4 densest sites.
- **Data volume**: PostgreSQL database of ~2–4 GB (inventory, attributes, and operational history) and `datashare`/NFS storage of ~120–250 GB (2 active distribution versions, custom packages, and MGI/MCS images).

> **NOTE:** **Illustrative Scenario B: educational network or large agency (~15,000 workstations across > 100 sites)**

- **Infrastructure**: 3-node Swarm cluster (8 vCPU, 32 GB RAM, and 250 GB local NVMe per node), redundant NFS server or storage array (2 TB), and PostgreSQL in **High Availability** mode (`pgpool`) or a dedicated external PostgreSQL server.
- **Concurrency and network**: simultaneous boot at the start of the school day (08:30–09:15) peaking at 300–500 syncs per minute; smoothed with staggered schedules (`4 weeks (by MID)`), `RATE_LIMIT` in HAProxy, and one `apt-cacher-ng` host per school absorbing over 95% of package downloads on the LAN.
- **Data volume**: PostgreSQL database of ~10–25 GB (`lshw` hardware trees, attributes, faults, and history) and NFS storage of ~500 GB–1.5 TB (multiple active projects, corporate repositories, and MGI/ISO images).

> **TIP:** **Quick guidelines for tuning replicas and PostgreSQL**: as a starting point for medium or large fleets, set `REPLICAS_core` between `2` and `4` (and add another replica if `CORE CPU AVG` in `/status` stays above 70% at peak hours) and `REPLICAS_worker` between `2` and `4` so Celery queues and PMS metadata builds do not back up. On PostgreSQL, allocate roughly **25% of node RAM** to `shared_buffers` and size `max_connections` to cover all `core`, `worker`, and `pgpool` pool processes.

#### Bandwidth and Concurrency Calculation

During a standard synchronization in which no new packages are downloaded, the information exchange between the client and the migasfree API (hardware inventory, system status, and assigned policies) is extremely lightweight, representing only a few **tens of kilobytes** per machine thanks to HTTP compression.

However, when a major update is released (for example, a 120 MB new version of a web browser) and 5,000 workstations log in within a 30-minute window:

- API query and status check traffic accounts for only a few megabytes.
- Package transfer will download over **600 GB** of data across the network.

To avoid line saturation and bandwidth collapse at the central headquarters, migasfree allows combining two key architectural techniques:

1. **Temporal Staggering via Schedules** (Schedule Delay via CID modular arithmetic, Chapter 14): Instead of dumping 600 GB in 30 minutes, a schedule rule (e.g., `4 weeks (by MID)`) distributes the download homogeneously and deterministically at a rate of 5% of the fleet per day, reducing traffic to a manageable 30 GB per day.
2. **Local Cache Servers in Remote Branch Offices**: They distribute content within each branch’s local network, preventing massive package traffic from traversing central WAN links.

#### Package Caching in Remote Branch Offices

In organizations with multiple geographic locations (such as regional schools, bank branches, or administrative offices), WAN communications links usually have limited bandwidth.

Control communication between the migasfree client and the server (inventory, attributes, policies, and synchronization) is very lightweight and is carried out directly in JSON format via HTTPS. However, when 50 workstations at a branch simultaneously download a 500 MB package update from the repositories, **25 GB** will be transferred over the WAN link, saturating the connection.

To optimize package download traffic exclusively, a caching proxy service such as apt-cacher-ng is installed on a permanent machine at the branch office (for example, the local branch server or an administration workstation):

1. **Service Installation**:

   ```bash
   sudo apt update
   sudo apt install apt-cacher-ng
   ```

2. **Client Configuration**:

   You do not need to maintain separate proxy files for APT or DNF: `migasfree-client` includes the native `Package_Proxy_Cache` directive (Client Settings). Simply set it in `migasfree.conf`—packaged with migasfree, of course—so every synchronization routes package downloads through that site’s local cache:

   ```ini
   # Fragmento de /etc/migasfree.conf (10.20.0.1 es la IP de la caché local)
   [client]
   Package_Proxy_Cache = 10.20.0.1:3142
   ```

How the optimized download workflow functions:

- The **first computer** at the branch requests a package from the repository: the cache service does not have it in local storage, downloads it once across the WAN link, and stores it on disk.
- The **remaining 49 computers** request the same package: the cache delivers it directly at gigabit local network (LAN) speed, reducing WAN link consumption by **98%**.

### Topologies

Migasfree v5 runs natively on **Docker Swarm**, letting you scale your physical footprint from a single budget server up to a high-availability cluster without changing a single line of application code.

#### Topology 1: Single-Node Server (Small and Medium Environments)

In organizations of up to 5,000 workstations, all stack microservices can coexist on a single physical host or powerful virtual machine.

- **Advantages**: Minimal operational complexity, lower resource consumption, and absence of network dependencies for storage.
- **Configuration**: In `cluster.conf`, set `DATASHARE_FS='local'`.
- **Limitation**: The host constitutes a Single Point of Failure (*SPOF*). It requires a rigorous external backup policy.

#### Topology 2: Multi-node Cluster

For medium and enterprise environments, the standard architecture consists of a Docker Swarm cluster distributed across at least **three nodes**:

Three architectural design principles apply to this topology:

1. **Cluster control**: In the current suite release, the topology uses a single *Manager* node governing the Docker Swarm cluster; extra nodes join as *Workers* via `migasfree-swarm join-worker` (Ch. 9). If a *Worker* node goes down, Swarm automatically reschedules its containers onto healthy nodes; however, the *Manager* remains the single point of failure (*SPOF*) for the Swarm control plane (see the Raft quorum warning in Ch. 9).
2. **Workload Segregation and Distribution**:
   - **Distributed and Balanced Services**: Transactional APIs (`core`), download server (`public`), repository compilers (`pms`), background queues (`worker`), and AI server (`mcp-server`) replicate and load-balance freely across all cluster nodes.
   - **Global Mode Services**: The ingress proxy (`proxy` with HAProxy) and the database maintain an active replica on each node in the swarm.
   - **Manager node constraints**: Certain control services that need direct access to the Docker daemon (such as `manager` and `portainer`) or in-memory session storage (`datastore` / Redis) are pinned exclusively to the *Manager* node using placement constraints.
3. **Decoupled Persistent Storage**: Shared data (packages, repositories, certificates, and MGI images) resides on an external storage server accessible to all nodes via **NFS**.
4. **Perimeter load balancing and actual control-plane availability**:
   - **External load balancer or VIP in front of global `proxy`**: running HAProxy in global mode across all three nodes will not prevent an outage if corporate DNS points to a single IP that goes down. In production, place a corporate load balancer or a **virtual IP (VIP with Keepalived/VRRP)** in front to distribute `80/443` traffic across live nodes.
   - **SPOF of `manager` and Redis (`datastore`)**: because both are pinned to the single *Manager* node, if that machine goes down, syncs and remote tunnels stop even while *Workers* remain alive. In the current architecture, the recommended mitigation is to run the *Manager* node on **hypervisor-level HA virtualization** (Proxmox HA, VMware HA, oVirt) so it restarts automatically on another physical host within minutes.

### Storage

In a multi-node cluster, stateless containers (such as `core`, `public`, `pms`, or `worker`) can be dynamically relocated to any *worker* node in the swarm upon hardware failure or maintenance tasks. For software packages, repository indexes, and MGI images to remain immediately accessible to any node assuming the load, file storage must be shared and centralized using **NFS**.

> **WARNING:** **Do not skimp on NFS disk or network speed**: if your NFS server sits behind a slow link or saturated disks, you will feel it across the whole cluster—`pms` index rebuilds will stall and `public` package downloads will crawl right at peak hours.

#### NFS Server Configuration

The NFS server must be installed on a machine independent of the cluster (or on a redundant NAS/SAN storage array):

1. **Service Installation and Creation of Export Directory**:

   ```bash
   sudo apt install nfs-kernel-server
   sudo mkdir -p /exports/migasfree-swarm
   ```

2. **Permissions Definition in `/etc/exports`**:

   ```text
   # Restringir estrictamente a las IPs de los nodos del clúster en la red de almacenamiento
   /exports/migasfree-swarm 192.168.10.11(rw,sync,no_subtree_check,no_root_squash) \
                            192.168.10.12(rw,sync,no_subtree_check,no_root_squash) \
                            192.168.10.13(rw,sync,no_subtree_check,no_root_squash)
   ```

   - **rw**: Grants read/write access exclusively to the cluster’s authorized IP addresses.
   - **sync**: Guarantees writes are confirmed to disk before replying, protecting the integrity of APT/RPM repositories against power outages.
   - **no_root_squash** (IP-restricted): Required so cluster containers can manage package and certificate permissions without POSIX conflicts. **Never** export this tree with `root` privileges (or `anonuid=0`) to an open `/24` subnet, as this directory holds the fleet’s GPG signing keys (`/keys/`) and mTLS CA.
3. **Application and Service Verification**:

   ```bash
   sudo exportfs -ra
   sudo systemctl restart nfs-kernel-server
   ```

4. **Firewall Rules on the NFS Server**:

   ```bash
   # Permitir el tráfico NFS únicamente desde las IPs de los nodos del clúster
   nodes=("192.168.10.11" "192.168.10.12" "192.168.10.13")
   for node in "${nodes[@]}"; do
       sudo ufw allow from "$node" to any port nfs
   done
   ```

> **TIP:** **Eliminating SPOF in Enterprise Storage:**

In large-scale deployments, the NFS server must not be an isolated machine. It is recommended to host the shared directory on NAS/SAN storage arrays with redundant controllers and RAID disks, or on high-availability distributed filesystems (such as Ceph, GlusterFS, or cloud storage like AWS EFS), ensuring that a storage failure does not paralyze the swarm.

#### Cluster Nodes Preparation

On **all** nodes making up the Swarm cluster, the NFS client package must be installed:

```bash
sudo apt install nfs-common
```

#### Automated Migration from Local Storage to NFS

If you started your deployment on a single server with local storage and wish to scale to a multi-node cluster with NFS, the procedure is very simple:

1. Stop all stack services:

   ```bash
   migasfree-swarm undeploy-all
   ```

2. Edit the `cluster.conf` file and update the NFS server connection parameters:

   ```bash
   DATASHARE_FS='nfs'
   DATASHARE_SERVER='192.168.10.50'
   DATASHARE_PATH='/exports/migasfree-swarm'
   DATASHARE_PORT='2049'
   ```

3. Execute the deployment command:

   ```bash
   migasfree-swarm deploy
   ```

4. The script automatically detects the storage mode change and asks whether you want to migrate existing data from the local volume to the NFS server without having to copy it by hand.

### Database

The PostgreSQL database engine constitutes the transactional heart of migasfree: it records computer inventory, attributes, package history, and operational events.

migasfree offers **three deployment strategies** controlled mainly by the `POSTGRES_HOST` variable in the `stack.conf` configuration file:

| Strategy              | POSTGRES_HOST                       | Deployed Services                   | Application Scenario                                              |
|-----------------------|-------------------------------------|-------------------------------------|-------------------------------------------------------------------|
| **Direct Internal**   | `'database'`                        | Direct `database` container         | Only use in single-node testing or development environments.      |
| **High Availability** | `'pgpool'`                          | `database` (global mode) + `pgpool` | **Production standard** in multi-node clusters.                   |
| **External Database** | `'10.0.0.50'` or `'db.company.com'` | No DB container                     | Managed databases (AWS RDS, Cloud SQL, or bare-metal PostgreSQL). |

To configure an **External Database**, simply set `POSTGRES_HOST` in `stack.conf` to the external server’s IP or FQDN (for example, `POSTGRES_HOST='10.0.0.50'`). When you run `migasfree-swarm deploy`, the tool detects that the host is external, skips deploying local database containers, and wires every microservice (`core`, `worker`, `manager`) straight to the remote instance.

> **WARNING:** **Risk in Multi-node Direct Internal Mode:**

In a multi-node cluster, `POSTGRES_HOST='database'` must not be used, since the Docker Swarm network would route write requests randomly to read-only replicas, triggering intermittent transactional errors. In multi-node clusters, the **High Availability** (`pgpool`) strategy must always be employed.

#### High Availability Strategy with Pgpool-II

In the high-availability strategy, the `database` service is deployed in global mode (one instance per node) configured with **PostgreSQL Streaming Replication**, while the `pgpool` service acts as an intelligent intermediary gateway:

Operational advantages and mechanisms of Pgpool-II in migasfree:

1. **Read query load balancing**: Read-intensive workloads (such as attribute evaluation or dashboard queries) are distributed evenly across all available replicas (the primary node is reserved for writes and transactions).
2. **Connection Pooling**: Reuses existing connections to the PostgreSQL engine, drastically reducing CPU overhead during massive synchronization spikes.
3. **Automatic replica reattachment (\*Auto-Attach\* and \*Auto-Failback\*)**: The `pgpool` service runs with `auto_failback = on` alongside a built-in lightweight watchdog that periodically probes nodes marked `DOWN` on `PORT_DATABASE` (default `5432`). As soon as a replica responds again after a reboot or brief outage, it triggers `pcp_attach_node` unattended to bring it back into the read pool without manual intervention. If you need to inspect or reattach a node manually, you can use the PCP tools inside the container:

   ```bash
   docker exec -it <id_contenedor_pgpool> pcp_node_info -h localhost -U migasfree -w
   docker exec -it <id_contenedor_pgpool> pcp_attach_node -h localhost -U migasfree -w <id_nodo>
   ```

4. **Preventing a split-brain and controlling primary failover**: if the network drops briefly and a replica decides to promote itself to primary on its own, you end up with two databases writing at the same time and corrupted data. To prevent this, `migasfree-swarm` disables blind automatic promotion (`failover_on_backend_error = off` and `failover_on_backend_shutdown = off`) and detaches any false primary (`detach_false_primary = on`). That way, switching primaries always stays under your control in `stack.conf`: if the main server suffers a permanent outage, you replace it in four steps:
   1. Select a healthy *Standby* node in the cluster (for instance, `worker-node-02`).
   2. Update `POSTGRES_PRIMARY_NODE = 'worker-node-02'` in `stack.conf`.
   3. Run `sudo migasfree-swarm deploy` from the *Manager*: the designated container detects the `standby.signal` file, executes `pg_ctl promote` automatically, and Pgpool-II resumes writes against the new primary.
   4. When the former primary comes back online, it starts as a replica according to `stack.conf`, detects its divergent local data, safely wipes it, and runs a clean `pg_basebackup` from the active primary to rejoin in sync.

> **WARNING:** **Two golden rules for Pgpool-II:**

- **Never run `pg_ctl promote` manually** inside a database container: you would cause a *split-brain* and drift out of sync with the state declared in `stack.conf`. Always use the declarative flow via `POSTGRES_PRIMARY_NODE`.
- **Lock down `PORT_DATABASE` in the firewall**: when using static IPs, `database` publishes `PORT_DATABASE` (`5432`) in *host* mode so `pgpool` can reach each replica. Restrict this port exclusively to the Swarm cluster node IPs and never expose it to the Internet.

### Security

When you manage thousands of corporate endpoints, your perimeter security has to be tight enough to protect both data in transit and every machine’s identity.

#### Port Isolation and Internal Networks

In migasfree v5, external exposure follows the principle of **least attack surface**:

- **Exposed Public Ports (HAProxy)**: Only ports **80/TCP** (HTTP redirection to HTTPS) and **443/TCP** (HTTPS / TLS) must be accessible from the corporate network or the Internet.
- **Isolated Internal Networks (\*Overlay Networks\*)**: All internal microservices (PostgreSQL on 5432, Redis on 6379, Core Django on 8080, Celery Workers, and Flower) communicate exclusively through encrypted virtual Docker Swarm networks, remaining invisible and inaccessible from the outside.
- **Management console access restriction (NETWORK_MNG and NETWORK_MCP)**: In `stack.conf`, `NETWORK_MCP` defaults to local-only access (`127.0.0.1`), whereas `NETWORK_MNG` starts with `0.0.0.0/0` by default. Before going live in production, restrict `NETWORK_MNG` exclusively to authorized administrative subnets or IP addresses to protect pgAdmin, RedisInsight, FileBrowser, Flower, and HAProxy Stats (see Server Settings).
- **Protection against Saturation and DDoS (RATE_LIMIT)**: HAProxy implements a request rate limiter configurable via `RATE_LIMIT` in `stack.conf` (by default 100 requests within a 10-second window per IP). This mechanism prevents looping clients or malicious massive requests from overwhelming core microservice transactional capacity.

#### The Hybrid Certificate Model

migasfree implements a dual cryptographic architecture separating user and browser access from low-level device authentication:

| Scope                               | Certificate Type                                           | Purpose and Behavior                                                                                                                                                             |
|-------------------------------------|------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Public / Web** (Frontend & APIs)  | Public SSL/TLS certificate (Let’s Encrypt or Corporate CA) | Allows administrators to access the web console and users to use `migasfree-play` without certificate warnings in their browsers.                                                |
| **Private / Devices** (Client mTLS) | mTLS certificates issued by the private migasfree CA       | Guarantees **mutual authentication**: the server cryptographically verifies the identity of each client, and the client verifies server legitimacy during every synchronization. |

Thanks to this separation, renewing the organization’s public web certificate does not affect or invalidate the certificates of thousands of clients already deployed across the fleet.

> **NOTE:** **Mandatory mTLS Activation in Production:**

In `stack.conf`, `MTLS` defaults to `False` to speed up initial setup and lab tests. In **production, however, you must set `MTLS = ‘True’` before opening the service** and redeploy the stack (`migasfree-swarm redeploy`) to enforce mutual client-certificate authentication, shielding admin access and traffic against spoofing.

#### Threat Model and Operational Security

Isolating firewall ports and enabling mTLS protects the perimeter, but perimeter defense alone does not solve day-to-day operational risks. Once migasfree governs thousands of production workstations, every machine runs its agent with maximum local privileges (`root` on Linux or `SYSTEM` on Windows), receives signed packages from your server, and obeys decisions made through the web console or the REST API.

You should look squarely at the four real surfaces where a serious production incident typically begins:

| Threat Vector                        | Production Impact                                                                                       | Mandatory Controls in migasfree                                                                                                      |
|--------------------------------------|---------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| **Formulas and Fault Definitions**   | Arbitrary remote code execution as `root` or `SYSTEM` across the entire fleet matched by the attribute. | Pre-activation script review, role separation (RBAC), pilot-group testing, and (for large teams) Git-versioned history.              |
| **mTLS Certificates and Private CA** | Impersonation of administrators or stolen machines, and global loss of trust if the CA is leaked.       | Immediate machine decommissioning (`Decommissioned`), account disabling, bounded certificate lifetimes, and `600` custody of the CA. |
| **Packaging Chain and GPG Signing**  | Malicious software injection or broken APT/YUM/WPT repository trust across the entire fleet.            | Nominal or CI `Packager` accounts for `MIGASFREE_PACKAGER_*`, separation from `Liberator`, and protection of `/keys/`.               |
| **Cluster Secrets and API Tokens**   | Persistent access to PostgreSQL, Redis, Portainer, or privileged console automations.                   | Corporate secrets vault for `migasfree-swarm secret`, least-privilege role tokens, and periodic rotation.                            |

##### Formulas and Fault Definitions as Remote Execution as root

Let us state this bluntly: every active Formula and Fault Definition executes code on clients as `root` (or `SYSTEM`) on every synchronization (Chapter 12). If someone compromises an account with the `Configurator` or `Superuser` role, or if a poorly validated script reaches production, the result equals arbitrary remote code execution (RCE) across every affected workstation:

- **Review every script before enabling it**: before saving a new formula or fault in the console, inspect it carefully—and if you work in a team, have a colleague take a look—to catch destructive commands, unquoted paths, external downloads, or slow loops. PostgreSQL backups already protect your scripts, though in larger teams or audited environments it can also pay off to keep a Git-versioned backup so you can inspect line-by-line diffs and roll back in seconds.
- **Separate permissions by role**: leave `Configurator` and `Superuser` strictly for the personal accounts of key leads. For day-to-day operations, use `Domain Admin` and `Liberator`—which cannot modify global formulas or faults—and reserve the `Packager` role solely for uploading software.
- **Test small before rolling out to everyone**: before assigning a new formula or fault to `SET-ALL SYSTEMS`, validate it in a lab and then on a small pilot group (for instance, the IT team’s machines). Always scope the operating system with **Included Attributes** and **Excluded Attributes** (such as `PLT-Linux`) and design fast, read-only checks that stay safe even if run repeatedly (idempotent).

##### mTLS Certificate Revocation and CA Lifecycle

Mutual mTLS trust only works if you know how to react quickly when a device goes missing or an administrator leaves the team:

- **On machine loss, theft, or compromise**: immediately change its status to **Decommissioned** in the web console (Chapter 19). This transition invalidates its mTLS certificates through the CA and certificate revocation list (*CRL*) managed by `manager` (Chapter 10), and also runs the preventive security cleanup that detaches its tags and direct `CID` assignments from deployments, sets, policies, and faults.
- **On administrator departure or compromise**: uncheck **Enabled** in *Configuration > User Profiles*—instead of deleting the user, so historical traceability stays intact—revoke their personal mTLS certificate in the `manager` service CA, and regenerate or revoke any API token associated with that identity.
- **Bounded lifetime for administrative certificates**: when issuing credentials with `migasfree-swarm url-admin-certificate` (Chapter 9), the default validity is `7305` days (20 years) to make quick starts easier. In production, specify a bounded validity aligned with your corporate policy (for example, `365` or `730` days) and schedule renewal before expiration.
- **Web certificate renewal versus private CA rotation**: renewing the public frontend TLS certificate (for example with `HTTPSMODE = 'auto'` or your corporate CA) is transparent to mTLS clients. By contrast, rotating or losing the private CA in `certificates/<STACK>/` breaks trust across the entire fleet and forces you to re-provision workstation certificates; protect its private keys with `600` permissions and off-site encrypted backups (Chapter 21).

##### GPG Signing and Package and Repository Chain of Trust

In migasfree, the software supply chain relies on two cryptographic layers that you must protect separately:

- **Packaging and upload layer** (`MIGASFREE_PACKAGER_*`): packaging workstations and CI/CD pipelines authenticate to the server using `MIGASFREE_PACKAGER_USER`, `MIGASFREE_PACKAGER_PASSWORD`, `MIGASFREE_PACKAGER_PROJECT`, and `MIGASFREE_PACKAGER_STORE` (Client Settings). Never use the superadmin credentials obtained from `migasfree-swarm secret` to upload packages: create dedicated named or service accounts with the `Packager` role, separating who builds and uploads packages (`Packager`) from who approves their rollout to machines (`Liberator`).
- **Server repository signing layer** (`/keys/`): the PMS microservices (`pms-apt`, `pms-yum`, `pms-wpt`, etc.) digitally sign repository indexes and packages using the key pair defined in `settings.py` via `MIGASFREE_PUBLIC_KEY`, `MIGASFREE_PRIVATE_KEY`, `MIGASFREE_PACKAGER_PUB_KEY`, and `MIGASFREE_PACKAGER_PRI_KEY` (Server Settings), stored under the `/keys/` directory of `datashare`.

To keep this chain of trust intact, restrict permissions on `/keys/` on both the NFS server and cluster nodes (read-only for the relevant service and `600` on private keys), lock down web access to *FileBrowser* through `NETWORK_MNG`, and keep GPG verification enabled on all external repositories (`gpgcheck=1` and pinned keyrings). If you suspect a private signing key has been exposed, run a planned rotation: generate a new key pair in `/keys/`, distribute the new public key to the fleet before switching repository signing, and then retire the compromised key.

##### Cluster Secret and REST API Token Rotation

Finally, enforce strict hygiene on the non-interactive credentials that sustain the platform and its integrations:

- **Master cluster secrets** (`migasfree-swarm secret`): the master passwords for PostgreSQL, Redis, Portainer, and the initial root account must live solely in your corporate secrets manager—never in Git repositories, internal wikis, or shell histories. Restrict SSH and `sudo` access to the *Manager* node, and rotate these credentials when superadministrators depart or exposure is suspected, followed by a controlled stack redeployment.
- **REST API tokens** (`Authorization: Token <token>`): the tokens described in the REST API Annex carry the same permissions as their user and **never expire on their own**. In production, follow four basic rules:
  1. Create dedicated service accounts with the minimum required permissions (for example, `Reader` for inventory or Nagios/Zabbix, and `Packager` for automated packaging tasks).
  2. Do not hardcode the token inside a script: pass it as a protected environment variable at runtime.
  3. Rotate it periodically (every 90–180 days) under *Configuration > User Profiles*.
  4. Always enforce strict TLS verification in your HTTP clients, without disabling it using flags like `curl -k` or `verify=False`.

> **NOTE:** **Architect’s note: separation of duties**

The golden rule in a mature fleet is that **no single operational account or CI runner should be able to complete the entire impact chain alone**. Whoever builds packages (`Packager`) should not be able to release them directly to production (`Liberator`), and whoever operates territorial deployments (`Domain Admin`) should not be able to modify global formulas that run as `root` across the whole fleet (`Configurator`). If a single leaked credential is enough to tamper with a package or formula and push it to `SET-ALL SYSTEMS`, a separation layer is missing in your operational design.

### Summary (High Availability)

You now have the sizing guidelines, local caches for remote sites, a Swarm cluster with NFS storage, PostgreSQL high availability via Pgpool-II without *split-brain*, and security controls over formulas, mTLS certificates, GPG keys, and server secrets.

With your infrastructure sized and protected, in Chapter 21 (Operations) you will cover day-to-day operations: backups, disaster recovery, zero-downtime upgrades, and gradual adoption.

## Operations

> > By failing to prepare, you are preparing to fail.
> > — Benjamin Franklin.

Once your cluster is sized and up and running, your day-to-day operations work focuses on four fronts you can never afford to neglect:

1. **Protect your data with zero excuses**: make sure no hardware failure costs you records or cryptographic keys through complete, atomic backups.
2. **Bring the service back fast**: keep tested steps ready to restore the entire platform in minutes after a disaster.
3. **Update without stopping the business**: apply new versions, security patches, and service redeploys without cutting off service to workstations.
4. **Adopt and migrate smoothly**: jump from legacy migasfree v4 installations or onboard computers already running in production (what is usually called a brownfield fleet) without breaking existing software or configurations.

In this chapter, you will walk through the commands, routines, and best practices to run and maintain migasfree every day without nasty surprises.

### Backups

To back up migasfree without leaving anything behind, you need to protect two distinct blocks, each with its own method:

1. **The databases (PostgreSQL and Redis)**:
   - **PostgreSQL (Database)**: stores the entire inventory of computers, projects, deployments, package history, formulas, attributes, policies, and users.
   - **Redis (Datastore)**: holds queued Celery tasks, in-flight messages, active sessions, and supervision notices (*watchdogs*).
2. **The shared files (\*Datashare\* / NFS)**:
   - Corporate software packages and generated repositories (APT, RPM, APK).
   - Operating system golden master images (MGI) and cloning ISO images (MCS).
   - Cryptographic certificates of the migasfree Certificate Authority (CA).

#### Automated Backups with migasfree-swarm

The `migasfree-swarm` tool includes an automated backup engine scheduled through the `BACKUP_CRON` variable in `stack.conf` (by default, running every night at 00:00):

```python
# Frecuencia programada de copias de seguridad en stack.conf
BACKUP_CRON = '0 0 * * *'
```

During each dump cycle, the system atomically writes two files to the cluster’s shared volume (accessible under `/exports/migasfree-swarm/<STACK>/dump/` or via browser at `https://datashare-<FQDN>/files/dump/`):

- **`migasfree.sql`**: Full PostgreSQL relational dump generated via `pg_dump` with minimal read locks (the process itself automatically executes a `VACUUM` cleanup).
- **`migasfree.rdb`**: Consolidated binary snapshot of the Redis database.

#### Generating Manual Backups

Before making any major infrastructure change (such as upgrading to a new major release or performing server hardware maintenance), you can trigger an immediate manual dump using the `migasfree-swarm` CLI:

```bash
# 1. Generar copia de seguridad por defecto (sobrescribe migasfree.sql y migasfree.rdb)
migasfree-swarm backup mi-stack

# 2. Generar una copia de seguridad etiquetada con marca temporal
migasfree-swarm backup mi-stack 2026-08-18-previo-actualizacion
```

The command will create the `2026-08-18-previo-actualizacion.sql` and `2026-08-18-previo-actualizacion.rdb` files in the dump directory.

#### NFS Shared Storage Backup

Database dumps alone are not enough to rebuild a lost infrastructure. For a backup to be truly recoverable from scratch, you must back up two additional assets beyond `dump/`:

- **The entire shared storage tree** (`/exports/migasfree-swarm/` on NFS, or the equivalent local volume): alongside packages (`/public/`) and golden images (`/pool/`), this directory holds each stack definition (`stack.conf`), the private Certificate Authority along with server and mTLS certificates (`certificates/<STACK>/` and `/ca-certificates/`), GPG/RSA cryptographic repository-signing keys (`/keys/`), custom Django settings (`/conf/settings.py`), and your `/plugins/`.
- **The local Manager node configuration**: the `/etc/migasfree-swarm/cluster.conf` file, which stores the cluster’s storage mode and NFS mount point.

```bash
# Ejecutar en el servidor NFS: respaldo incremental del árbol completo
rsync -aAXv --delete /exports/migasfree-swarm/ /mnt/backup-externo/migasfree-swarm/

# Respaldar también la configuración de clúster desde el nodo Manager
cp -a /etc/migasfree-swarm/cluster.conf /mnt/backup-externo/migasfree-swarm/cluster.conf.bak
```

> **WARNING:** **Impact of losing platform keys and certificates:**

If you lose the `certificates/<STACK>/` directory without a backup, the regenerated mTLS Certificate Authority changes and breaks mutual trust across the entire deployed fleet, forcing you to re-provision workstation certificates. Likewise, losing `/keys/` prevents signing repositories with the original key and causes APT and RPM to reject updates until the new public key is redistributed. See the mTLS revocation policy, `/keys/` custody, and secret rotation rules in Chapter 20.

### Restore

When a failure occurs, the first step is distinguishing what broke: logical corruption in PostgreSQL or Redis on a healthy cluster can be resolved in minutes, whereas physical loss of the *Manager* node or NFS server requires rebuilding the underlying storage and configuration before loading database dumps.

> **WARNING:** **A backup you have never restored is an act of faith**: the classic trench scare happens when someone backs up `migasfree.sql` every night but forgets `/keys/`, `certificates/`, and `stack.conf`. When the server dies, the database comes back, yet neither clients trust the new server nor package managers accept the new signatures.

#### Logical restoration of database and cache

When shared storage and cluster services remain intact but you need to roll back data corruption or a failed upgrade, run these three steps from the *Manager* node:

1. **Step 1: Stop the proxy service**: By temporarily removing the global `proxy` service, ports 80 and 443 are immediately closed across all cluster nodes. No clients can connect or sync, while internal database (PostgreSQL) and datastore (Redis) services remain active on Swarm virtual networks:

   ```bash
   docker service rm mi-stack_proxy
   ```

2. **Step 2: Execute dump restoration**: Run the `restore` command specifying the stack name (and optionally the desired dump tag). The process will terminate residual active connections, recreate the PostgreSQL database from the `.sql` file, and load the Redis snapshot from the `.rdb` atomically:

   ```bash
   # Restaurar volcados por defecto (migasfree.sql y migasfree.rdb)
   migasfree-swarm restore mi-stack

   # O restaurar un volcado histórico específico
   migasfree-swarm restore mi-stack 2026-08-18-previo-actualizacion
   ```

3. **Step 3: Redeploy the stack and restore traffic**: Reapply the stack deployment. Docker Swarm will recreate the `proxy` container on all nodes within seconds, resuming normal client handling:

   ```bash
   migasfree-swarm deploy mi-stack
   ```

#### Total disaster recovery (loss of the Manager or NFS)

If an incident involves physical destruction of the NFS server, the *Manager* node, or both (for example, unrecoverable hardware failure or a *ransomware* attack), follow this strict sequence to bring the platform back online while preserving the cryptographic identity of the entire fleet:

1. **Restore shared NFS storage**: on the new NFS server or storage array, restore the entire `/exports/migasfree-swarm/` tree from your external backup (including `stack.conf`, `certificates/<STACK>/`, `/ca-certificates/`, `/keys/`, `/conf/`, `/dump/`, `/pool/`, and `/public/`) and verify strict permissions (`600`) on private keys and PEM files.
2. **Prepare the new Manager node and restore `cluster.conf`**: install Docker, `nfs-common` (for NFS deployments), and the `migasfree-swarm` script. Restore `/etc/migasfree-swarm/cluster.conf` from your external backup, or run `sudo migasfree-swarm config` pointing to the restored NFS server.
3. **Bring up the base stack and rejoin Workers**: run `sudo migasfree-swarm pull` and `sudo migasfree-swarm deploy` on the new *Manager* to initialize Docker Swarm, create the *overlay* networks, and start services using the `stack.conf`, CA, and GPG/RSA keys recovered on NFS. In multi-node clusters, rejoin *Worker* nodes with `sudo migasfree-swarm join-worker`.
4. **Temporarily block incoming traffic**: remove `proxy` with `docker service rm mi-stack_proxy` to prevent workstations from syncing against the newly initialized empty database.
5. **Restore the transactional plane**: run `sudo migasfree-swarm restore mi-stack` (or pass a specific historical tag) to load `migasfree.sql` and `migasfree.rdb`.
6. **Reopen service and verify end to end**: run `sudo migasfree-swarm deploy mi-stack`, verify `sudo migasfree-swarm info` (all services active), log into the web console with an administrator mTLS certificate, and run `migasfree sync` on a canary workstation to confirm that both the server CA and GPG/RSA package signatures validate cleanly.

#### 3-2-1 backup policy and retention

Relying on a single directory on the same server for fleet continuity means accepting that a power failure or malicious encryption will wipe out live data and backups together. Apply the **3-2-1** rule tailored to migasfree by combining the built-in backup engine with encrypted external copies:

| 3-2-1 Layer                | Recommended implementation                                                                                                                                                | What it protects against                                                             |
|----------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| **Copy 1 (Local)**         | Daily `BACKUP_CRON` dumps in `/exports/migasfree-swarm/<STACK>/dump/` alongside the active NFS tree.                                                                      | Logical recovery within minutes after accidental deletions or failed migrations.     |
| **Copy 2 (Second medium)** | Deduplicated, encrypted incremental backup (e.g., **BorgBackup** or **Restic**) to an independent NAS or server, covering `/exports/migasfree-swarm/` and `cluster.conf`. | Disk failure, NFS server outage, or physical loss of the *Manager* node.             |
| **Copy 3 (Off-site)**      | Encrypted replica—preferably immutable (*append-only*) against *ransomware*—stored at another physical site, external S3/MinIO object storage, or tape.                   | Fire, theft, severe server-room power failure, or administrative account compromise. |

As a baseline retention policy, keep a GFS rotation (**7 daily**, **4 weekly**, and **6–12 monthly** backups) and always store the BorgBackup/Restic encryption key or passphrase in a corporate secrets manager outside the production server.

#### Periodic restore testing protocol

A backup that has never been restored cannot be trusted; you will only know your true RPO (*Recovery Point Objective*: the maximum window of data you accept losing, 24 h with daily `BACKUP_CRON`) and RTO (*Recovery Time Objective*: maximum time to resume operations) once you have timed a real drill.

Establish this minimum cadence within your operations team:

- **Weekly automated verification**: a scheduled script after the nightly dump that validates the existence, recent timestamp, and non-zero size of `migasfree.sql`, `migasfree.rdb`, `cluster.conf`, and the files under `certificates/<STACK>/` and `/keys/`.
- **Quarterly full drill**: full restoration from scratch inside an isolated virtual machine (disconnected from the production network so it never interferes with live clients) passing four acceptance criteria:
  1. **Transactional integrity**: loading `migasfree.sql` and `migasfree.rdb` without import errors and verifying consistent counts of computers, projects, and deployments in PostgreSQL.
  2. **Cluster health**: `migasfree-swarm info` shows 100% of services active with no restart loops in Portainer or `docker service ps`.
  3. **Cryptographic identity**: validating web access with an administrator mTLS certificate and signing a test repository with the restored key from `/keys/`.
  4. **RTO measurement**: timing the total elapsed time from a clean boot to final verification and updating internal runbooks whenever deviations arise.

### Upgrades

One of the major benefits of the microservice architecture on Docker Swarm in migasfree v5 is the ability to apply software upgrades with **zero downtime**.

The cluster web manager (`migasfree manager`) continuously monitors the availability of newly published releases. When an update is available, the **TAG** badge on the top bar displays a red notification dot warning that the cluster is not running the latest published version.

The upgrade procedure consists of two phases: pre-downloading images across all nodes and applying the live rolling update.

1. **Pre-download new Docker images on all nodes**: To guarantee instantaneous container replacement without uneven download times between machines, new images must be pre-pulled on each node. Click on the red dot on the **TAG** in the top panel to open the *Pre-download images on all nodes* wizard. After entering Portainer credentials, the system will centrally pull all images on all nodes (*Manager* and *Workers*).
2. **Apply the rolling update from the Manager node**: Once every node has pulled the new images, update `migasfree-swarm` and trigger the deploy from the *Manager* node:

   ```bash
   # Ejecutar ÚNICAMENTE en el nodo Manager
   wget -O - http://migasfree.org/pub/install-swarm | bash
   migasfree-swarm deploy mi-stack
   ```

When running deployment, an instant **rolling update** is performed:

1. Starts a new container with the updated image alongside the old container.
2. Verifies that the internal healthcheck responds successfully (HTTP 200).
3. Redirects HAProxy traffic towards the new container.
4. Stops and removes the old container cleanly.

If the new container fails during startup, Swarm aborts the operation and keeps traffic on the previous container, preventing any service disruption. After deployment completes, the web panel automatically refreshes the **TAG** in real time and the red indicator disappears.

> **WARNING:** **SQL schema migrations and rollbacks**: zero-downtime *rolling updates* apply to minor releases compatible with the current database. Whenever a new major release runs PostgreSQL (Django) schema migrations, always take a `migasfree-swarm backup mi-stack` beforehand: if you need to roll back after altering the SQL schema, reverting the Docker image tag is not enough—you must also restore that prior dump.

#### Restarting and Redeploying a Single Service

If you wish to restart or force an update of a specific microservice without touching the rest of the stack, use the `redeploy` command:

```bash
# Redesplegar únicamente el servicio generador de repositorios APT (PMS)
migasfree-swarm redeploy pms-apt
```

### Progressive Adoption and Transition

In the real world, you rarely start from a blank canvas. When deploying migasfree v5, you usually inherit a migasfree v4 platform already serving hundreds of machines, or run into an existing (*brownfield*) fleet full of production GNU/Linux and Windows computers that you cannot wipe overnight.

In this section, you will see how to plan both transitions without interrupting your users’ daily work or losing control over existing configurations.

#### Migration and Coexistence from migasfree v4 to v5

The jump from migasfree v4 to v5 is no minor upgrade: it moves from two classic containers (`database` and `server`) with no mutual authentication to a Docker Swarm microservices architecture featuring a private mTLS CA, Pgpool-II, MGI/MCS, and native Windows support with WPT (Chapter 4).

> **NOTE:** **Key new features compared to migasfree v4:**

- **Master Images (MGI), project templates, and MCS cloning**: automated recipes to build BIOS/UEFI images and deploy them over network or USB.
- **High availability and file pool**: [pgpool-II](https://www.pgpool.net/) to pool and balance PostgreSQL queries, and [Filebrowser](https://filebrowser.org/) to manage the `/pool/` storage space via the web.
- **mTLS security and reverse tunnels (`migasfree-agent`)**: per-computer X.509 certificates and remote SSH/VNC/RDP support without VPNs or inbound ports.
- **Windows integration**: [windows-package-tool](https://github.com/migasfree/windows-package-tool) (WPT) as a pragmatic adapter since Windows lacks a unified native OS PMS, alongside [lshw-windows-emulator](https://github.com/migasfree/lshw-windows-emulator).
- **TDA analytics and MCP server**: 3D maps based on [Mapper](https://tda-mapper.readthedocs.io/en/main/) and read-only natural-language queries (`mcp_ro`) from AI assistants.

Depending on your fleet size and available maintenance window, you can choose between two proven transition strategies:

| Strategy                        | How It Works                                                                                                                                                                                 | When to Choose It                                                                                                                         |
|---------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| **Parallel wave-based rollout** | A clean v5 cluster is stood up alongside v4, Projects, Formulas, and stores are replicated, and clients migrate in batches by pointing to the new server.                                    | **Recommended for large fleets**: minimal risk, zero global outage, and instant rollback by keeping v4 alive in parallel.                 |
| **In-place conversion**         | You freeze v4 during a scheduled maintenance window, convert the database and store using the official `migasfree-swarm/migration` scripts from the *Manager* node, and point clients to v5. | Mid-sized fleets with highly complex history that prefer not to rebuild deployments from scratch and can afford a planned cutover window. |

Whether you choose parallel waves or a direct conversion tested first on a staging clone, watch four technical coexistence points during the transition:

- **v4 client registration storm control**: when hundreds of legacy clients attempt to register against the new v5 backend in parallel, they can overwhelm initial admission. Tune `API_V4_REGISTER_RATE_LIMIT_MAX` (default `50`) and `API_V4_REGISTER_RATE_LIMIT_WINDOW` (default `30` s) in `/conf/settings.py` according to the pace of each wave (Server Settings).
- **Ownership of client configuration between v4 and v5**: remember that in `migasfree-client` v4 the `/etc/migasfree.conf` file belonged to the package itself, whereas in v5 that is no longer the case (Chapter 8). Package the target configuration beforehand (for example, via `acme-migasfree-client` using `dpkg-divert` or drop-in files) so `Server` and `Project` are not lost when upgrading the client.
- **Orderly activation of mTLS and the agent**: on its first sync against v5, each machine requests its mTLS certificate from the new CA. Deploy `migasfree-agent` alongside the v5 client, restart it after initial registration to open the WebSocket tunnel, and verify the sync queue under `/status` (Chapter 22).
- **Coexistence period and read-only standby**: do not power off or delete the v4 server on cutover day. Keep it frozen in read-only mode for two to four weeks in case you need to recover a legacy package or roll back a pilot wave before decommissioning it.

##### Prerequisites Before Conversion

If you choose a direct conversion from an existing migasfree v4 server, get four things ready before running your first command:

- **Deployed v5 cluster with network reachability**: the `migasfree-swarm` stack must already be up and running, and the *Manager* node must be able to reach the source v4 PostgreSQL server over the network.
- **Port 5432 conflict**: if v4 and v5 temporarily coexist on the same host, reassign the published port of v4 PostgreSQL to `5433` (as detailed in the Recipes) to leave `5432` free for v5.
- **Physical repositories and cryptographic keys**: copy or sync the v4 packages (typically under `/var/lib/migasfree/data/`) to the v5 shared volume (`MEDIA_ROOT` in `core`) and copy `/var/lib/migasfree/keys/` verbatim to the v5 `/keys/` directory to preserve package signing and endpoint communication.
- **Reviewing `settings.py`**: do not blindly copy `/var/lib/migasfree/conf/settings.py` from v4 because many legacy directives break v5 container startup; let v5 generate its base file and carry over only the necessary settings (LDAP, SMTP, or `MIGASFREE_PACKAGER`).

##### Automated Procedure with migasfree-swarm/migration

The `install-swarm` installer only downloads the `/usr/bin/migasfree-swarm` executable, so clone the `migasfree-swarm` repository on the *Manager* node and change into `migration/`. That directory contains the full orchestrator `migrate-v4-to-v5.sh`, the relational module `migrate-db.sh`, and `reset-v5.sh` for resetting trial environments (all of them auto-discover `STACK` by looking up `*_core`, defaulting to `devel` or overridable with `export STACK=<my-stack>`).

```bash
# En el nodo Manager: clonar el repositorio y entrar en migration/
git clone https://github.com/migasfree/migasfree-swarm.git
cd migasfree-swarm/migration

# Sintaxis:
# bash migrate-v4-to-v5.sh OLD_HOST OLD_PORT [OLD_DB] [OLD_USER] [OLD_PWD] [DUMP_FILE]

# Opción A: migrar desde un servidor v4 activo
bash migrate-v4-to-v5.sh 192.168.1.100 5433 migasfree migasfree mi_clave

# Opción B: migrar desde un volcado SQL (crea y limpia un postgres:13 temporal)
bash migrate-v4-to-v5.sh localhost 5433 migasfree migasfree migasfree /ruta/dump.sql

# Opción C: autodescubrimiento si existe un contenedor local llamado db-v4 en el 5433
bash migrate-v4-to-v5.sh
```

Under the hood, the orchestrator initializes the v5 schema, imports the v4 database, repopulates Redis caches and stats, relocates stores, signs packages, and regenerates indexes while logging the full run to `/tmp/migration_v5_<YYYYMMDD_HHMMSS>.log`; at the same time it merges legacy v4 groups into standard v5 roles:

##### Automatic mapping of legacy v4 → v5 groups

| Groups in migasfree v4                       | Standard group in migasfree v5   |
|----------------------------------------------|----------------------------------|
| `Read`, `Computers`, `Query`                 | `Reader`                         |
| `device add`, `device management`, `Devices` | `Device installer`               |
| `Check`                                      | `Computer Checker`               |
| `Change Software Configuration`              | `Liberator`                      |
| `System`                                     | `Domain Admin`                   |
| `Conjuntos Change`                           | `Configurator`                   |

If you need to reset a test environment with `reset-v5.sh` or oversee the modular migration (`migrate-db.sh` and `migrate-packages`) step by step, you can find the detailed procedure in the Recipes.

##### Post-Migration Validation and Caveats

> **IMPORTANT:** **Deployment counters after migrating from v4:** migasfree v4 did not store a detailed execution history per deployment. Consequently, upon landing in v5, the **Done** (OK/Error) counters will start at `0`; by contrast, the **Pending** counters are accurately calculated from current assignments of operational computers.

Complete these four checks before signing off on the maintenance window:

1. **Cluster health and log**: inspect `/tmp/migration_v5_*.log` and confirm that all microservices report healthy at `https://<FQDN>/services/status` or via `migasfree-swarm info`.
2. **Inventory and store integrity**: log into the web console as an administrator and verify that migrated computers, projects, repositories, and packages appear without anomalies.
3. **Permissions and merged groups**: review **Groups and User Profiles** in the console to confirm that every legacy administrator retains the exact expected visibility.
4. **End-to-end test on a canary endpoint**: run `migasfree sync` on a pilot computer to verify that it downloads the newly signed indexes and records its sync in v5.

#### Onboarding Brownfield Fleets Already in Production

You do not need to wait for a hardware refresh or reimage the entire fleet with MGI and MCS (Chapter 6) before governing your machines with migasfree. A brownfield fleet—live computers installed manually or via earlier tools—can be onboarded in **four zero-risk phases**:

1. **Phase 1 — Passive inventory (“observation mode”)**: install `migasfree-client` configured with `Auto_Update_Packages = False` and `Manage_Devices = False` (Client Settings) pointing to a project whose initial deployments are **empty** (with no packages under *Packages to install* or *Packages to uninstall*). That way it is impossible to alter existing software: migasfree never uninstalls existing applications unless explicitly declared in *Packages to uninstall*, and with `Auto_Update_Packages` disabled it does not upgrade packages on its own either, while still collecting full hardware inventory (`lshw`), software inventory, and attributes (Chapter 19).
2. **Phase 2 — Classify and package without breaking what already works**: inspect in the console and in TDA what varied software is installed, define your Formulas, Tags, and Domains, and build your configuration packages using `dpkg-divert` or files in `.d` directories (Chapter 8) so you do not overwrite users’ existing settings until you decide to standardize them.
3. **Phase 3 — Enable updates by pilot groups and waves**: set `Auto_Update_Packages = True` first on a pilot group (IT team and volunteers), verify that synchronizations cause no conflicts, and roll out deployments in waves using **Schedules** (Chapter 14).
4. **Phase 4 — Standardize the fleet at the pace of repairs and hardware refreshes**: there is no need to wipe the whole organization over a weekend. Whenever an older workstation breaks down, gets replaced, or changes user, reinstall it with your clean MGI images via MCS (Chapter 6). Within a few cycles, the entire fleet will be unified without disruptive outages.

##### Mass Deployment on GNU/Linux with Ansible or SSH

On live GNU/Linux workstations and servers you can automate onboarding in observation mode with an idempotent **Ansible** playbook (or a `pssh`/SSH loop in smaller fleets), omitting `migasfree-play` on headless servers:

```yaml
- name: Incorporar parque Linux brownfield en modo observación
  hosts: linux_brownfield
  become: true
  vars:
    migasfree_server: "migasfree.acme.com"
    migasfree_project: "Debian-12"
  tasks:
    - name: Instalar certificado de la CA corporativa
      ansible.builtin.get_url:
        url: "https://{{ migasfree_server }}/pool/install/ca-{{ migasfree_server }}.crt"
        dest: "/usr/local/share/ca-certificates/ca-{{ migasfree_server }}.crt"
        mode: "0644"
      notify: Actualizar almacén CA

    - name: Instalar cliente y agente desde repositorio interno
      ansible.builtin.apt:
        name:
          - migasfree-client
          - migasfree-agent
        state: present
        update_cache: true

    - name: Escribir migasfree.conf en modo observación sin cambios
      ansible.builtin.copy:
        dest: /etc/migasfree.conf
        mode: "0644"
        content: |
          [client]
          Server = {{ migasfree_server }}
          Project = {{ migasfree_project }}
          Auto_Update_Packages = False
          Manage_Devices = False

    - name: Ejecutar primera sincronización de inventario
      ansible.builtin.command: migasfree sync
      args:
        creates: "/var/migasfree-client/mtls/{{ migasfree_server }}/cert.pem"

    - name: Asegurar agente de túnel remoto activo
      ansible.builtin.service:
        name: migasfree-agent
        state: restarted
        enabled: true
  handlers:
    - name: Actualizar almacén CA
      ansible.builtin.command: update-ca-certificates --fresh
```

##### Mass Deployment on Microsoft Windows via GPO

On Windows fleets joined to **Active Directory**, deploy the suite using a **computer startup GPO** (*Computer Configuration > Policies > Windows Settings > Scripts > Startup*) running with `SYSTEM` privileges. Because [windows-package-tool](https://github.com/migasfree/windows-package-tool) (`WPT`) isolates each package inside its own virtual environment under `%PROGRAMDATA%\wpt\` and registers binaries in `App Paths` without altering the global `%PATH%` variable (Chapter 17), it coexists cleanly with legacy MSI or EXE installers:

```powershell
# Script de arranque por GPO (idempotente, contexto SYSTEM)
$ErrorActionPreference = "Stop"
$ConfDir  = "$env:PROGRAMDATA\migasfree-client"
$ConfFile = "$ConfDir\migasfree.conf"
if (Test-Path $ConfFile) { exit 0 }

$Server  = "migasfree.acme.com"
$Project = "Windows-11"
$WptPkg  = "$env:TEMP\wpt.tar.gz"

# En entornos con HTTPSMODE='manual' (CA propia), distribuye primero la CA por GPO nativa de
# Active Directory (Trusted Root Certification Authorities) o impórtala desde un recurso interno
# (p. ej. SYSVOL) antes de usar Invoke-WebRequest por HTTPS:
$CaUnc = "\\acme.com\SYSVOL\acme.com\certs\ca-$Server.crt"
if ((Test-Path $CaUnc) -and -not (Get-ChildItem Cert:\LocalMachine\Root | Where-Object { $_.Subject -like "*$Server*" })) {
    Import-Certificate -FilePath $CaUnc -CertStoreLocation Cert:\LocalMachine\Root | Out-Null
}

if (-not (Test-Path "$env:PROGRAMDATA\wpt\windows-package-tool")) {
    Invoke-WebRequest -Uri "https://$Server/pool/install/wpt.tar.gz" -OutFile $WptPkg
    $WptStage = "$env:TEMP\wpt-stage"
    New-Item -ItemType Directory -Force -Path $WptStage | Out-Null
    tar -xf $WptPkg -C $WptStage
    $env:WPT_INSTALL_DIR = "$env:PROGRAMDATA\wpt\windows-package-tool"
    & python "$WptStage\pms\install.py"
}

Set-Content -Path "$env:PROGRAMDATA\wpt\sources.list" `
  -Value "https://$Server/src/$Project/REPOSITORIES/ migasfree"
& wpt update
& wpt install migasfree-client lshw-windows-emulator migasfree-agent migasfree-play

New-Item -ItemType Directory -Force -Path $ConfDir | Out-Null
Set-Content -Path $ConfFile -Value @"
[client]
Server = $Server
Project = $Project
Auto_Update_Packages = False
Manage_Devices = False
"@

& migasfree sync
Restart-Service migasfree-agent -ErrorAction SilentlyContinue
```

> **NOTE:** **Architect’s note: visibility first, control second**

The most expensive mistake when onboarding a *brownfield* fleet is enabling `Auto_Update_Packages = True` or listing packages in *Packages to uninstall* from day one. Always deploy in observation mode for the first two weeks: you will be surprised by the legacy versions and hidden local dependencies you uncover, and auditing them first prevents mass incidents when you turn on automated convergence.

### Summary (Operations)

With automated 3-2-1 backups (PostgreSQL, Redis, NFS, and `cluster.conf`), a rehearsed Disaster Recovery procedure, rolling upgrades without downtime, and transition paths from v4 or *brownfield* fleets, you can run migasfree in production without fearing a major outage or a painful migration.

In Chapter 22 (Observability) you will close this block by monitoring both server health and fleet health.

## Observability

> > What cannot be measured cannot be improved. And what is not improved always degrades.
> > — William Thomson.

When you manage thousands of computers syncing every day, you cannot afford to fly blind. If a workstation stops receiving a package, fails auto-registration, or a microservice slows down, you need observability tools to pinpoint the root cause in seconds.

So nothing slips past you, in migasfree you will watch two distinct yet equally important fronts: **server health** (ensuring containers, databases, and the network handle the load smoothly) and **fleet health** (ensuring your users’ computers sync, update, and do not accumulate errors).

In this chapter, you will learn to:

- Apply the **“Zero Alerts”** philosophy as a daily operational discipline.
- Interpret **`/status`** metrics (health, synchronizations, *backpressure*, and PostgreSQL/Pgpool-II) and **diagnostic web consoles** with `consoles-dev` / `consoles-pro`.
- Extract and analyze **execution traces and real-time logs** in Docker Swarm and Portainer.
- Monitor **fleet functional health** and audit incidents in natural language using the **MCP server and Artificial Intelligence**.
- Troubleshoot the **client workstation** (`--debug`, mTLS, and `migasfree-agent`) and apply **symptom-based troubleshooting playbooks**.

### Zero Alerts

Observability does not start when a service crashes or a user calls support: it starts with a **proactive check at the beginning of each workday**. In Chapter 19 (Data), you covered the **9 built-in alerts** of the Alert Center; here we focus on the daily operational habit:

> **NOTE:** **The golden rule of proactive support**: check the Alert Center first thing every morning, investigate every deviation (package errors, health faults, orphan packages, or delayed computers), resolve it, and mark it **checked**. Keeping the counter at **zero alerts** prevents small latent issues from piling up into a wider outage.

### Platform

The operations plane focuses on server monitoring, sync telemetry, Docker Swarm container health, database performance, and proxy transport throughput.

#### The /status Portal and Real-Time Telemetry

The central web console at `https://<SERVER_FQDN>/status` gives you a unified view of microservice health, traffic metrics, and direct links to the cluster’s operational consoles:

Its three main views let you read the server’s pulse in seconds:

1. **Services**: Displays an interactive grid with every *stack* component, its icon, and its *healthcheck* badge. It acts as a direct gateway to interfaces such as Flower, pgAdmin, RedisInsight, HAProxy, and interactive OpenAPI schemas.
2. **Synchronizations**: Summarizes overall server state (`SERVER STATUS`, e.g., `HEALTHY` or under contention), average core CPU usage (`CORE CPU AVG`), and the sampling interval (`SAMPLING INT.`, set to 15 s by default via `METRICS_RECORDING_INTERVAL`), alongside two time-series charts: **Synchronization Attempts** and **Core CPU Load**. If `core` CPU exceeds `SYNC_MAX_CORE_LOAD` (90% by default), `manager` activates *backpressure*: it queues requests and asks clients to wait a little so the server is not saturated.
3. **Database and Pgpool-II**: Summarizes database response time (`GATEWAY LATENCY`), average CPU usage (`DB CPU AVG`), and active nodes (`CLUSTER NODES`), along with charts for latency, CPU, and reads, writes, and errors per minute (`Reads QPM`, `Writes WPM`, and `Errors EPM`). If latency exceeds `SYNC_MAX_DB_LATENCY` (0.5 s by default), Redis likewise triggers *backpressure* to space out synchronizations and keep PostgreSQL from running out of connections. Below, the **Cluster Status (Pgpool-II)** table lists each node’s primary or replica role (`PRIMARY`/`STANDBY`), status (`ONLINE`/`OFFLINE`), CPU, replication delay (`REPLIC. LAG`), reads, writes, and errors.

#### On-Demand Diagnostic Consoles and Portainer

To dig deeper when something goes sideways on the platform, `migasfree-swarm` lets you spin up the auxiliary consoles (pgAdmin, RedisInsight, and Flower) on demand to 1 replica from the *Manager* node and scale them back to 0 replicas when finished for security and resource savings:

```bash
migasfree-swarm consoles-dev   # Habilitar consolas auxiliares
migasfree-swarm consoles-pro   # Desactivarlas tras la intervención
```

Main tools accessible from `/status` depending on the symptom:

- **HAProxy Stats**: Active connections, req/s, response times, and *backend* health (`core`, `manager`, `tunnel`).
- **Flower**: Running Celery tasks, pending or failed PMS repository indexing jobs, and retries.
- **pgAdmin and RedisInsight**: Slow SQL queries, PostgreSQL locks, replica state, and Redis memory usage.
- **Filebrowser**: Quick browsing of backup dumps (`dump/`), MGI images (`pool/mgi/`), and packages.
- **Swagger UI**: Interactive OpenAPI documentation to test REST *endpoints* on the fly.
- **Portainer**: Visual Docker Swarm management to see which node runs each replica, inspect CPU/RAM usage, open live shells, and stream *logs*.

The following figures show the five most useful auxiliary consoles for daily troubleshooting (HAProxy Stats, Flower, pgAdmin, RedisInsight, and Filebrowser), accessible from `/status`:

#### Traceability and Log Inspection

Docker Swarm centralizes standard output (*stdout*) and error (*stderr*) streams from all containers in the swarm. The `docker service logs` command allows following the activity of any component live:

```bash
# 1. Seguir los registros de migasfree Core en tiempo real (Django / Uvicorn)
docker service logs -f mi-stack_core

# 2. Inspeccionar los registros del gestor de repositorios de paquetes (PMS)
docker service logs -f mi-stack_pms-apt

# 3. Ver las últimas 100 líneas del registro del proxy inverso
docker service logs --tail 100 mi-stack_proxy

# 4. Inspeccionar la actividad del servidor de túneles remotos
docker service logs -f mi-stack_tunnel
```

Key metrics to watch in logs:

- **Memory usage in the PMS**: During massive indexing of large repositories, metadata calculation may require temporary RAM spikes.
- **Synchronization API response times**: In proxy logs, requests to `/api/v1/safe/synchronizations/` should typically resolve in under **200 ms**. Times over 2 seconds indicate database connection saturation or contention in complex formulas.

To prevent container logs from consuming disk space on cluster nodes over time, it is recommended to configure automatic log rotation in the `/etc/docker/daemon.json` file of each host machine:

```json
{
  "log-driver": "json-file",
  "log-opts": {
    "max-size": "50m",
    "max-file": "3"
  }
}
```

#### External alerts and metrics/log export

In large fleets, checking the web console in the morning is not enough: integrate the platform with the monitoring stack your team already runs (**Zabbix**, **Nagios**, or **Prometheus/Grafana**) to receive email, webhook, Slack, or Telegram alerts as soon as something drifts:

- **Proactive alerts via REST API**: schedule periodic checks against the health and alert endpoints (`/api/v1/token/`) to trigger notifications when unchecked errors grow, delayed computers spike, or `/status` reports high database latency.
- **External metrics**: native **HAProxy** stats (exposed in `/status`) and **PostgreSQL** counters can be scraped via standard exporters into Prometheus and Grafana to retain months of historical trends.
- **Centralized logging**: if you need long-term audit retention beyond Docker’s 150 MB local rotation, configure the `syslog` or `journald` driver in the Docker daemon to forward container output to a central log server (Graylog, Grafana Loki, or ELK).

### Fleet

The application plane focuses on the health of the managed fleet: whether workstations are correctly converging towards their desired state, which deployment policies are being applied, and where functional errors concentrate.

#### Fleet Health and Status

From the migasfree web interface, the administration team oversees fleet health through three direct workflows:

1. **Delayed computer detection**: On the top bar, the **Alert Center** displays a real-time counter of *Delayed computers* (machines that have exceeded the maximum unsynced threshold). Clicking on the alert—or navigating to **Data > Computers** and applying date filters—yields the exact list of powered-off, disconnected, or communication-impaired machines.
2. **Convergence and deployment auditing**: To verify the application of software policies across the fleet:
   - **Deployment progress**: In the **Release > Deployments** menu, each scheduled deployment includes a temporal progress bar (*ScheduleProgress*) reflecting percentage completion according to schedule.
   - **Workstation simulation**: In the header of any computer card (**Data > Computers**), the **Simulate synchronization** action runs the workstation’s formulas and attributes live, breaking down the exact list of applicable deployments and packages.
   - **Software inventory**: The **Software** tab on the computer card displays the catalog of packages currently installed and reported by the client.
3. **Fault and execution error inspection**: When a package manager (APT, DNF/YUM, Pacman, APK) returns an error exit code or an audit script detects a local anomaly, the event is classified on the dashboard:
   - **Unchecked faults**: Functional or hardware anomalies captured by local scripts.
   - **Unchecked errors**: Critical failures during workstation synchronization processes.

   Clicking on the alert (or browsing to **Data > Errors** or **Data > Faults**) allows inspecting the full terminal trace emitted by the client to diagnose root causes.

#### AI-Assisted Diagnostics (MCP)

In fleets with thousands of computers, traditional troubleshooting often involves analyzing dozens of relational tables or writing complex SQL queries to correlate failures across package versions, attributes, and timestamps.

The [Model Context Protocol](https://modelcontextprotocol.io/) (MCP) integrated into migasfree allows modern AI assistants (such as Antigravity, Claude Desktop, or Cursor) to act as real-time observability analysts, querying the database via a read-only user account:

```text
Revisa los fallos de sincronización registrados en las últimas 6 horas.
Identifica qué equipos han fallado, qué paquete ha provocado el error
y resume los motivos principales agrupados por proyecto.
```

The assistant analyzes the relational schema, crafts a read-only SQL query, and generates a structured report with an executive incident summary:

> **NOTE:** For full MCP server architecture, tools catalog, and step-by-step connection guides, see Annex: AI Assistant Integration.

### Client

When a machine fails to apply expected policies or behaves strangely, you have three local and remote troubleshooting techniques to close the observability loop:

> **TIP:** **Before blaming the server, check the terminal and the clock**: running `sudo migasfree --debug sync` on the affected workstation saves you hours chasing ghosts on the server. And if you see a mysterious mTLS error on a freshly booted PC, check NTP first—just a few minutes of clock skew will quietly break certificates with no obvious warning.

#### 1. Running the Client in Debug Mode

Running `migasfree` with the `--debug` switch (or `-u -d`) displays in the terminal exhaustive details of each convergence protocol stage:

```bash
# Ejecutar la sincronización en modo depuración con máximo detalle
sudo migasfree --debug sync
```

The output will detail each synchronization cycle phase:

- Configuration and execution options (server, project, certificate path, and environment).
- Formula code retrieval, evaluation, and upload of computer attributes.
- Retrieval, execution, and reporting of fault definitions (*faults*).
- Key download, repository configuration, and PMS metadata synchronization.
- Resolution and execution of mandatory packages to install or purge, plus system upgrades.
- Retrieval and configuration of logical devices (such as printers and drivers).
- Upload of software inventory and consolidation of features assigned to the computer.

#### 2. Verifying mTLS Cryptographic Identities

Certificates identifying the computer to each configured server are stored in the protected directory `/var/migasfree-client/mtls/<server>/` (e.g., `/var/migasfree-client/mtls/migasfree.acme.com/`):

- **`ca.pem`**: Public Certificate Authority (CA) certificate of migasfree.
- **`cert.pem`**: Public client certificate (contains the computer identifier in `UUID_CID` format in its *Common Name*).
- **`key.pem`**: Private client key (with restrictive `0600` permissions).

You can verify the client certificate’s identity and validity by inspecting its *Subject*:

```bash
# Inspeccionar el Common Name (UUID_CID) y la validez del certificado
openssl x509 -in /var/migasfree-client/mtls/migasfree.acme.com/cert.pem -noout -subject -dates
```

And verify mutual authentication (mTLS) and the TLS *handshake* against the server using `curl`:

```bash
# Probar la negociación mTLS contra el servidor
curl -v --cacert /var/migasfree-client/mtls/migasfree.acme.com/ca.pem \
     --cert /var/migasfree-client/mtls/migasfree.acme.com/cert.pem \
     --key /var/migasfree-client/mtls/migasfree.acme.com/key.pem \
     https://migasfree.acme.com/api/v1/public/keys/repositories/
```

You will know the mTLS handshake succeeded because:

- The TLS trace shows `SSL certificate verify ok` and completes the handshake without cryptographic alerts.
- The server accepts the client identity and responds with an HTTP `200 OK` code.
- The response body returns the JSON object containing the repositories’ public key.

#### 3. Diagnosing Remote Tunnels with migasfree-agent

If the workstation refuses remote SSH, VNC, or RDP connections from the web console, check the tunnel service status:

```bash
# Comprobar el estado del servicio en Linux
sudo systemctl status migasfree-agent

# O inspeccionar los registros del servicio en tiempo real
sudo journalctl -u migasfree-agent -f
```

> **NOTE:** **Quick diagnostics on Windows workstations**: on Windows hosts, check the sync log at `%WINDIR%\temp\migasfree.log`, the mTLS store at `%PROGRAMDATA%\migasfree-client\mtls\`, the tunnel service status with `nssm status migasfree-agent`, and the package manager log at `%TEMP%\wpt.log` (Chapter 17).

### Symptom-Based Troubleshooting Playbooks

When an alarm rings in production, going straight to the symptom saves critical minutes. These five diagnostic paths cover the most frequent incidents:

1. **Client fails to sync or gets HTTP `502` / `504` / `403`**: Run `sudo migasfree --debug sync` on the workstation. If it returns `403` or a TLS error on a freshly booted machine, check the client’s NTP clock before regenerating certificates. If you see `502`/`504` or `429`, check the `RATE_LIMIT` threshold and tail `docker service logs -f <STACK>_proxy` alongside `<STACK>_core` and `<STACK>_manager`.
2. **Celery queue stalls or repositories stop regenerating metadata**: Run `migasfree-swarm consoles-dev`, open **Flower** from `/status`, and locate failed or stuck tasks. Inspect `docker service logs -f <STACK>_worker` and `<STACK>_pms-*`, confirm `datastore` (Redis) is responsive, and verify that the shared NFS volume is neither saturated nor mispermissioned.
3. **Pgpool-II flags a node down (`OFFLINE`) or database latency climbs**: Check the **Database and Pgpool-II** tab in `/status`. If a node shows `OFFLINE` or a growing replication delay (`REPLIC. LAG`), inspect `docker service logs <STACK>_pgpool` and `<STACK>_database` to catch network drops or long-running SQL locks before the load brake (`SYNC_MAX_DB_LATENCY`) kicks in.
4. **A broken package blocks APT/DNF across dozens of endpoints**: Filter the error in **Data > Errors** and use **Simulate sync** on the computer card to see which deployment is delivering it. Immediately disable or fix the offending deployment and release a patched package (or remove the broken one) so the next sync restores a clean state without manual intervention.
5. **Remote tunnel (`migasfree-agent`) fails to connect or rejects a command**: Check `systemctl status migasfree-agent` and `journalctl -u migasfree-agent -n 50` on the workstation, and test the TLS handshake with `curl -v https://<FQDN>/tunnel`. If the connection opens but the remote command fails, make sure it starts with `migasfree` and uses no *shell* redirections or pipes, since the agent only allows running the `migasfree` binary (Client Settings).

### Summary (Observability)

With the **Zero Alerts** habit, the `/status` dashboard, on-demand consoles, the MCP server, and the five symptom-based troubleshooting paths, you have everything you need to spot and fix issues before users call the help desk.

> **TIP:** For common issues while the server is up (NTP clock drift, `403` errors, or queries about failing machines), you can lean on the FAQ entries built into the MCP server; if the server itself is down returning `502` or `504`, check the `proxy` and `core` logs and the official documentation in your local repository first.

With this chapter you close **Part IV** and the main body of *fun with migasfree*. Thank you for sticking with me this far: I invite you to share one last thought in the Epilogue, and right after it you have V. Reference and Annexes as a quick desk reference.

## Epilogue

> Blessed is he who invented sleep, a cloak that covers all human thoughts.
> — Miguel de Cervantes

If you’ve made it this far without skipping chapters just looking for the magic recipe to fix the third-floor printer, you have my utter respect and admiration.

But before you head back into the trenches, how about a coffee? I like to think we’re sitting face to face to share one final thought.

You probably know that familiar paradox of ours: the better you do your job, the more invisible you become. If everything boots up, printers don’t fail, and apps behave, there will always be someone thinking:  *“so what does the sysadmin actually do, if this runs by itself?”*.

Package management suffers from the same paradox: it works so well every day that we take it for granted. Relegated to “black magic”, we use it daily to install third-party software, yet we don’t use it to package our own configurations—wasting a gem of engineering. We forget that simplicity is not only beautiful: it works.

That very spirit drives migasfree: a project forged by sysadmins rebelling against the daily chaos that devours our working hours. The automation it offers gives us back what truly matters: time to think, experiment, be surprised, and, why not, *have fun*.

Open the console, set up your lab, tinker, craft your own formulas, break things (without wrecking production), lean on AI to package that configuration effortlessly, and release it.

It has been a pleasure sharing this experience and my little beatitudes with migasfree with you. And now excuse me, that cloak of sleep is beginning to cover me…

## V. Reference and Annexes

With the main journey complete, this final part brings together all the book’s quick technical reference material in a single block: the complete parameter reference for both the server and the client, alongside practical guides, programmatic interfaces, and the glossary of terms.

> **NOTE:** The **Server Settings** and **Client Settings** sections serve as the **main configuration reference** for migasfree. The narrative chapters (Chapter 10 and Chapter 16) describe the architecture and behavior; here all directives and their default values are consolidated, so these tables take precedence over any other mention in the book.

- **Server Settings**: `cluster.conf`, `stack.conf`, and `settings.py` directives, with practical guidance by fleet profile.
- **Client Settings**: `migasfree.conf` parameters, environment variables, data paths, lifecycle hooks, `migasfree-play`, and `migasfree-agent`.
- **Cookbook**: practical, reproducible solutions to common administration scenarios.
- **REST API**: token authentication, OpenAPI schemas, and automation examples.
- **AI Integration**: MCP server setup, privacy/GDPR, and natural-language queries.
- **CLI Reference**: quick cheat sheet of essential client, server, and packaging commands.
- **PMS Reference**: essential package management commands by family (APT/dpkg, DNF/RPM, ZYpper, Pacman, APK, and WPT).
- **Glossary**: reference definitions of key migasfree and SCM terminology.

## Server Settings

> Order and simplification are the first steps toward the mastery of a subject.
> — Thomas Mann

The day-to-day stability of migasfree depends on how you tune every layer of its infrastructure. A production deployment never sits still: it will ask you to calibrate networking, load ceilings, access policies, the database, and backend constants as your organization grows.

In this reference guide you will walk through all configuration files for the server and `migasfree-swarm`, organized in three layers:

1. **The infrastructure and cluster layer** (`cluster.conf`).
2. **The service stack and deployment layer** (`stack.conf`).
3. **The backend layer** (`settings.py`).

While in Chapter 10 (Stack) you learned the purpose of each service, here you will find the details of each directive, its default value, and practical guidance for choosing the right values for your fleet profile.

### Cluster

The `cluster.conf` file defines global storage properties and shared data support across the Docker Swarm cluster. This file resides on the manager node and is consulted during infrastructure deployment and initialization.

- **Standard location on manager node**: `/etc/migasfree-swarm/cluster.conf`

#### Storage Directives

The migasfree infrastructure requires a shared storage space (*datashare*) hosting package repositories, stores, backups, and mTLS certificates.

| Variable           | Technical Description                                                                                                                                                   |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `DATASHARE_FS`     | Type of shared filesystem. Supported values: `local` (for single-node or lab environments) and `nfs` (for multi-node production clusters).  *(Default: `local`)*. |
| `DATASHARE_SERVER` | IP address or fully qualified domain name of the NFS server exporting shared volumes.  *(Mandatory when `DATASHARE_FS=nfs`)*.                                     |
| `DATASHARE_PATH`   | Absolute path exported on the NFS server where data for all stacks will reside.  *(Default: `/exports/migasfree-swarm`)*.                                         |
| `DATASHARE_PORT`   | TCP/UDP network port used for communication with the NFS service.  *(Default: `2049`)*.                                                                           |

#### Production Configuration Example

In a high-availability cluster with network storage, `cluster.conf` adopts the following structure:

```ini
# /etc/migasfree-swarm/cluster.conf
DATASHARE_FS="nfs"
DATASHARE_SERVER="192.168.10.50"
DATASHARE_PATH="/exports/migasfree-swarm"
DATASHARE_PORT="2049"
```

> **NOTE:** If `DATASHARE_FS="local"` is selected, migasfree-swarm will use local directories on the manager node (typically under `/var/lib/docker/volumes/`), which disables data container mobility across different compute nodes.

### Stack (Server Settings)

Each service stack deployed in migasfree-swarm has its own `stack.conf` file. This file governs operational behavior, networking, security, and container sizing for that specific instance.

- **Location in Datashare console**: `/stack.conf` (at the root of the stack volume).

> **TIP:** **Two classic first-cluster slip-ups**: leaving `NETWORK_MNG` wide open to the world on an exposed server—or forgetting to open `NETWORK_MCP` beyond `127.0.0.1` when connecting a remote assistant and hitting a `403`—and forgetting to set `*_console` replicas back to `0` in production, wasting memory for nothing.

Below are its directives grouped by operational domain:

#### Identity, Network, and General Access

These govern public identity and ingress ports of the HAProxy edge load balancer:

| Variable     | Description                                                                                                                                                                           |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `STACK`      | Identifying name of the stack. Assigned during initial deployment; do not modify manually.                                                                                            |
| `FQDN`       | Fully qualified domain name through which clients and administrators access the server.  *(Default: `migasfree.acme.com`)*.                                                     |
| `FQDN_IP`    | IP address automatically captured from the host’s `/etc/hosts` file. Useful in dev environments or networks without a DNS server. If empty, standard DNS resolution is used.          |
| `TZ`         | Time zone applied to all stack containers to synchronize timestamps.  *(Default: `Europe/Madrid`)*.                                                                             |
| `PORT_HTTP`  | Port on which the cluster listens for incoming HTTP requests.  *(Default: `80`)*.                                                                                               |
| `PORT_HTTPS` | Port on which the cluster listens for secure HTTPS requests.  *(Default: `443`)*.                                                                                               |
| `RATE_LIMIT` | Maximum number of requests permitted within a 10-second window from the same IP and URL before returning an anti-DDoS HTTP 429 (*Too Many Requests*) code.  *(Default: `100`)*. |

#### Edge Security and Certificates

| Variable      | Description                                                                                                                                                                                                                                                                                                                                            |
|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `HTTPSMODE`   | TLS certificate issuance and management mode. Supported options: `manual` (custom or locally generated self-signed certificates) or `auto` (automatic issuance and renewal via Let’s Encrypt ACME HTTP-01 challenge).  *(Default: `manual`)*.                                                                                                    |
| `MTLS`        | When set to `True`, HAProxy requires mutual TLS authentication using X.509 certificates issued by the internal CA, both for each workstation’s **machine certificates** (`migasfree-client` and `migasfree-agent`) and for **administrator certificates** in the browser when accessing administrative consoles and APIs.  *(Default: `False`)*. |
| `NETWORK_MNG` | Space-separated list of IP addresses or CIDR networks authorized to access administrative consoles (Flower, pgAdmin, RedisInsight, HAProxy Stats).  *(Default: `0.0.0.0/0`)*.                                                                                                                                                                    |
| `NETWORK_MCP` | Addresses authorized to communicate with the MCP (*Model Context Protocol*) server. Restricted to local access (`127.0.0.1`) by default.                                                                                                                                                                                                               |
| `MCP_RO_USER` | Read-only PostgreSQL user used by the MCP server and the `tda` service to query the database without write permissions.  *(Default: `mcp_ro`)*.                                                                                                                                                                                                  |

> **WARNING:** In production environments exposed to open networks, always restrict `NETWORK_MNG` to your corporate management subnets to prevent public exposure of consoles.

#### PostgreSQL Database and Replication

These directives control connections to the relational database engine and the Pgpool-II cluster:

| Variable                | Description                                                                                                                                                                                                                                                                                                   |
|-------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `POSTGRES_HOST`         | Database engine connection mode. Internal options: `pgpool` (high-availability gateway with read/write splitting) or `database` (direct single-node connection). If an external IP or FQDN is provided, internal services are not deployed and the remote host is connected to.  *(Default: `pgpool`)*. |
| `POSTGRES_PORT`         | Internal communication port for PostgreSQL or Pgpool.  *(Default: `5432`)*.                                                                                                                                                                                                                             |
| `PORT_DATABASE`         | Port published in *host* mode on cluster nodes. Required when using Pgpool-II with static IPs so the gateway can reach database nodes across the Swarm cluster.  *(Default: `5432`)*.                                                                                                                   |
| `POSTGRES_DB`           | Name of the main application database.  *(Default: `migasfree`)*.                                                                                                                                                                                                                                       |
| `POSTGRES_USER`         | Owner user of the migasfree database.  *(Default: `migasfree`)*.                                                                                                                                                                                                                                        |
| `REPLICATION_USER`      | Technical user used for streaming physical replication connections.  *(Default: `repuser`)*.                                                                                                                                                                                                            |
| `POSTGRES_PRIMARY_NODE` | Name of the Swarm cluster node acting as primary write node for PostgreSQL.  *(Default: `node-1`)*.                                                                                                                                                                                                     |
| `POSTGRESQL_CONF`       | Pipe-separated list of configuration parameters injected into `postgresql.conf` (e.g., `work_mem=64MB|max_connections=100`).  *(Default: `work_mem=32MB`)*.                                                                                                                                             |

#### In-Memory Datastore (Redis)

| Variable     | Description                                                                                                                                                                   |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `REDIS_HOST` | Host of the Redis service. In standard setups, `datastore` is used; if using an external server outside the cluster, specify its IP or FQDN.  *(Default: `datastore`)*. |
| `REDIS_PORT` | Connection port to the Redis service.  *(Default: `6379`)*.                                                                                                             |
| `REDIS_DB`   | Logical database index within the Redis instance.  *(Default: `0`)*.                                                                                                    |

#### Scalability and Replica Sizing

Allows configuring the number of running instances for each stack microservice:

| Variable                     | Microservice Function                                                                                                                                                                |
|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `REPLICAS_core`              | Instances of the synchronization engine and core business logic (Django / backend).  *(Default: `1`)*.                                                                         |
| `REPLICAS_public`            | Nginx web servers for serving static files and package repositories.  *(Default: `1`)*.                                                                                        |
| `REPLICAS_worker`            | Celery background workers responsible for asynchronous processing.  *(Default: `1`)*.                                                                                          |
| `REPLICAS_tunnel`            | TCP/WebSocket tunnel relay servers for mTLS remote access.  *(Default: `1`)*.                                                                                                  |
| `REPLICAS_console`           | Administrative management web frontend (Vue/Quasar frontend).  *(Default: `1`)*.                                                                                               |
| `REPLICAS_pms`               | Instances for each package manager service enabled in `PMS_ENABLED` (`pms-apt`, `pms-yum`, `pms-pacman`, `pms-apk`, `pms-wpt`).  *(Default: `1`)*.                             |
| `REPLICAS_mcp_server`        | Instances of the MCP server (`mcp-server`) for natural-language queries from AI assistants.  *(Default: `1`)*.                                                                 |
| `REPLICAS_database_console`  | pgAdmin 4 console. Easily enabled or disabled with `migasfree-swarm consoles-dev` / `migasfree-swarm consoles-pro`.  *(Default: `1` in development, `0` in production)*. |
| `REPLICAS_datastore_console` | RedisInsight console. Managed alongside the other consoles with `migasfree-swarm consoles-dev` / `consoles-pro`.  *(Default: `1` in development, `0` in production)*.    |
| `REPLICAS_worker_console`    | Celery Flower console. Managed with `migasfree-swarm consoles-dev` / `consoles-pro`.  *(Default: `1` in development, `0` in production)*.                                |

#### Packaging, Analytics, Maintenance, and Proxy Services

| Variable             | Description                                                                                                                                                                                                    |
|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `PMS_ENABLED`        | Comma-separated list of package managers enabled on the server. Allows restricting managers based on distributions present in the fleet.  *(Default: `pms-apt, pms-yum, pms-pacman, pms-apk, pms-wpt`)*. |
| `TUNNEL_CONNECTIONS` | Maximum concurrent connection capacity of the multi-protocol relay tunnel (recommended between 10000 and 65000 with `ulimit -n 524288` in production).  *(Default: `50000`)*.                            |
| `BACKUP_CRON`        | Standard crontab syntax scheduling daily dumps of PostgreSQL and Redis databases (at midnight).  *(Default: `00 00 * * *`)*.                                                                          |
| `HTTP_PROXY`         | HTTP proxy URL used for outbound connections during image and ISO building (e.g., `http://proxy.acme.com:8080`).  *(Default: empty)*.                                                                          |
| `HTTPS_PROXY`        | HTTPS proxy URL for outbound connections during build tasks.  *(Default: empty)*.                                                                                                                              |
| `NO_PROXY`           | Comma-separated list of hostnames or IP addresses that should bypass the proxy (e.g., `localhost,127.0.0.1,.acme.com`).  *(Default: empty)*.                                                                   |
| `HAS_KEYBOARD`       | Determines if the runtime environment has interactive keyboard/console input.  *(Default: `true`)*.                                                                                                      |
| `TDA_SCHEDULE`       | Crontab-formatted schedule on which the TDA analysis service recalculates fleet similarity maps (3:00 AM by default, so it does not compete with daytime load).  *(Default: `0 3 * * *`)*.            |

#### Saturation Control and Queuing (Anti-Collapse Strategy)

These directives act as a circuit breaker when thousands of clients sync at the same time, protecting the database without dropping requests:

> **TIP:** **Your lifesaver after a power outage**: after a site-wide blackout or the first morning back from holidays, hundreds of machines try to sync in the same minute. With `SYNC_MAX_CONCURRENCY` and `SYNC_MAX_DB_LATENCY`, the server queues the overflow cleanly instead of knocking over PostgreSQL.

| Variable                      | Behavior and Operational Thresholds                                                                                                                 |
|-------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| `SYNC_MAX_DB_LATENCY`         | Maximum allowed database latency (seconds). If exceeded, incoming requests are automatically queued.  *(Default: `0.5`)*.                     |
| `SYNC_MAX_CORE_LOAD`          | Maximum CPU load percentage on `core` instances before considering the node saturated and diverting traffic to the queue.  *(Default: `90`)*. |
| `SYNC_MAX_CONCURRENCY`        | Maximum number of concurrent synchronizations processed simultaneously from the queue.  *(Default: `50`)*.                                    |
| `SYNC_QUEUE_PROCESS_INTERVAL` | Interval in seconds with which the dispatcher checks and drains queued requests.  *(Default: `30`)*.                                          |
| `METRICS_RECORDING_INTERVAL`  | Performance metrics sampling frequency in the cluster (seconds).  *(Default: `15`)*.                                                          |
| `METRICS_RETENTION_LIMIT`     | Metrics retention duration in Redis memory (4 hours).  *(Default: `14400`)*.                                                                  |

### Backend

The core of the migasfree backend (`core`), built on Django (complemented by the FastAPI microservices `manager` and `tda`), features a set of operational settings defined in its internal configuration package (`migasfree/settings/`).

#### Configuration Override (settings.py)

Instead of editing the server’s source code, you can customize both [standard Django (5.2) directives](https://docs.djangoproject.com/en/5.2/ref/settings/) (SMTP email, authentication, logging…) and migasfree-specific constants through an external override file:

- **Location in Datashare console**: `/conf/settings.py`

#### Computer Registration and Lifecycle

These constants govern how the backend admits, catalogs, and inventories workstations:

| Directive                           | Default Value and Operational Purpose                                                                                                                         |
|-------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `MIGASFREE_AUTOREGISTER`            | **Default**: `True`. Allows new clients contacting the server for the first time to automatically register into inventory.                                    |
| `MIGASFREE_DEFAULT_COMPUTER_STATUS` | **Default**: `'assigned'`. Initial status assigned to new computers. Options: `assigned`, `reserved`, `unknown`, `in repair`, `available`, or `unsubscribed`. |
| `MIGASFREE_HW_PERIOD`               | **Default**: `30`. Interval in days after which the client re-gathers and uploads the complete hardware inventory.                                            |
| `MIGASFREE_INVALID_UUID`            | **Default**:  *(list of UUIDs)*. List of clone or factory-defective motherboard UUIDs that migasfree invalidates to avoid collisions.                         |
| `MIGASFREE_COMPUTER_SEARCH_FIELDS`  | **Default**: `('id', 'name')`. Fields used to index and search computers in public API queries.                                                               |

#### Corporate Identity and Support

Defines contact info, branding, and visual notification timeout intervals:

| Directive                         | Default Value and Operational Purpose                                                                                                                                                                                           |
|-----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `MIGASFREE_ORGANIZATION`          | **Default**: `'My Organization'`. Corporate name displayed in headers, reports, and public interfaces.                                                                                                                          |
| `MIGASFREE_HELP_DESK`             | **Default**:  *(Contact text)*. Informative message, email, or support link displayed to users on error.                                                                                                                        |
| `MIGASFREE_SECONDS_MESSAGE_ALERT` | **Default**: `1800`. Threshold in seconds (30 minutes) after which an unfinished sync or lack of recent messages flags the computer as a **Delayed computer** in the Alert Center and expires active messages on the dashboard. |

#### Automatic Change Notifications

The server can automatically log and alert administrators upon changes in workstation identity or connectivity:

| Directive                       | Monitored Event (Default: False)                                                        |
|---------------------------------|-----------------------------------------------------------------------------------------|
| `MIGASFREE_NOTIFY_NEW_COMPUTER` | Alerts upon onboarding and registration of a new workstation.                           |
| `MIGASFREE_NOTIFY_CHANGE_UUID`  | Alerts if the computer’s motherboard or UUID changes compared to the registered value.  |
| `MIGASFREE_NOTIFY_CHANGE_NAME`  | Alerts if the operating system hostname is renamed.                                     |
| `MIGASFREE_NOTIFY_CHANGE_IP`    | Alerts if the computer contacts the server reporting a different IP address than usual. |

#### Scripting Languages for Properties and Faults

The `MIGASFREE_PROGRAMMING_LANGUAGES` variable defines supported code interpreters to evaluate dynamic property formulas and fault diagnostic scripts:

```python
# Intérpretes soportados en /conf/settings.py
MIGASFREE_PROGRAMMING_LANGUAGES = (
    (0, 'bash'),
    (1, 'python'),
    (2, 'perl'),
    (3, 'php'),
    (4, 'ruby'),
    (5, 'cmd'),
    (6, 'powershell'),
)
```

#### Cryptography and Key Names

Identifies public and private key files (hosted in the internal key store) used for package signing and cryptographic security:

| Directive                    | Default File and Purpose                                                                           |
|------------------------------|----------------------------------------------------------------------------------------------------|
| `MIGASFREE_PUBLIC_KEY`       | **File**: `'migasfree-server.pub'`. RSA/JWT public key of the server.                              |
| `MIGASFREE_PRIVATE_KEY`      | **File**: `'migasfree-server.pri'`. RSA/JWT private key of the server.                             |
| `MIGASFREE_PACKAGER_PUB_KEY` | **File**: `'migasfree-packager.pub'`. Public key for package verification.                         |
| `MIGASFREE_PACKAGER_PRI_KEY` | **File**: `'migasfree-packager.pri'`. Private key for digitally signing packages and repositories. |

#### Microservices, Paths, and Rate Limiting

| Directive                            | Default Value and Purpose                                                                                          |
|--------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| `MIGASFREE_MANAGER_URL`              | **Default**: `'http://manager:8080'`. Address of the FastAPI Manager microservice for tunnels and remote commands. |
| `MIGASFREE_STORE_TRAILING_PATH`      | **Default**: `'stores'`. Relative subdirectory for file stores and deployments.                                    |
| `MIGASFREE_REPOSITORY_TRAILING_PATH` | **Default**: `'repos'`. Relative subdirectory for software package repositories.                                   |
| `MIGASFREE_EXTERNAL_TRAILING_PATH`   | **Default**: `'external'`. Relative subdirectory for external resources and repositories.                          |
| `MIGASFREE_TMP_TRAILING_PATH`        | **Default**: `'tmp'`. Internal temporary subdirectory.                                                             |
| `API_V4_REGISTER_RATE_LIMIT_MAX`     | **Default**: `50`. Allowed registration requests for v4 clients within the time window.                            |
| `API_V4_REGISTER_RATE_LIMIT_WINDOW`  | **Default**: `30`. Time window in seconds for registration rate calculation.                                       |

#### Integrated External Actions (MIGASFREE_EXTERNAL_ACTIONS)

Allows embedding custom buttons and shortcuts in the migasfree web console to interact with computers directly from the browser:

```python
# Ejemplo de configuración de acciones remotas en /conf/settings.py
MIGASFREE_EXTERNAL_ACTIONS = {
    "computer": {
        "ping": {"title": "PING", "description": "Comprobar conectividad ICMP"},
        "ssh": {"title": "SSH", "description": "Conexión remota por consola segura"},
        "vnc": {"title": "VNC", "description": "Control remoto gráfico", "many": False},
        "sync": {"title": "SYNC", "description": "Forzar sincronización remota (migasfree sync)"},
        "install": {
            "title": "INSTALL",
            "description": "Instalar un paquete remoto",
            "related": ["deployment", "computer"],
        },
    },
    "error": {
        "clean": {"title": "Limpiar", "description": "Eliminar historial de fallos"},
    },
}
```

### Guidance by Deployment Profiles

With so many directives, a quick guide on which variables to adjust based on fleet characteristics is essential. The following recommendations complement the hardware sizing covered in Part IV (Production):

| Fleet Scenario                                                    | Directives to Review                                                                 | Practical Recommendation                                                                                                                                        |
|-------------------------------------------------------------------|--------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Homogeneous fleet** (Debian/Ubuntu only)                        | `PMS_ENABLED`                                                                        | Limit active managers to `'pms-apt'`: fewer services, smaller attack surface.                                                                                   |
| **Thousands of workstations syncing at the start of the workday** | `SYNC_MAX_*`, `METRICS_RECORDING_INTERVAL`                                           | Increase `SYNC_MAX_CONCURRENCY` and monitor latency with `SYNC_MAX_DB_LATENCY`: the queue strategy will protect the database.                                   |
| **Server exposed to the Internet**                                | `HTTPSMODE`, `MTLS`, `NETWORK_MNG`, `RATE_LIMIT`                                     | Use `HTTPSMODE='auto'` (Let’s Encrypt) or `'manual'` with a corporate or commercial certificate, enable mTLS, and restrict management networks to your subnets. |
| **Administrators connecting from a private subnet**               | `NETWORK_MNG`                                                                        | Replace `0.0.0.0/0` with the corporate subnet (e.g. `192.168.1.0/24`).                                                                                          |
| **Remote branches with slow WAN**                                 | `TUNNEL_CONNECTIONS`, `BACKUP_CRON`                                                  | Size the tunnel for expected concurrency and schedule backups during off-peak hours.                                                                            |
| **Unneeded development consoles**                                 | `REPLICAS_database_console`, `REPLICAS_datastore_console`, `REPLICAS_worker_console` | Set them to `0` in production to free memory.                                                                                                                   |
| **High notification and audit volume**                            | `MIGASFREE_*` (backend), `POSTGRESQL_CONF`                                           | Tune `MIGASFREE_HW_PERIOD` and change alerts, and optimize `work_mem`.                                                                                          |

For the workstation counterpart, see Client Settings.

## Client Settings

> The best way to predict the future is to invent it.
> — Alan Kay

Both your workstations and managed servers are where migasfree policies and deployments come to life. Their local tools give you room to adapt to any scenario: machines tucked behind a proxy, branch-office nodes on tight links, or scheduled hardware audits.

In this reference you will see the detailed settings and directives for the three components running on client machines:

1. **The synchronization and inventory client** (`migasfree-client`).
2. **The application catalog graphical interface** (`migasfree-play`).
3. **The secure remote access and tunnel agent** (`migasfree-agent`).

### migasfree-client (Client Settings)

`migasfree-client` negotiates attributes with the server, builds dynamic repositories, installs software, and captures hardware inventory. All of its behavior starts in `migasfree.conf`.

#### Configuration File Location

The default location of the file depends on the operating system:

- **GNU/Linux**: `/etc/migasfree.conf`
- **Microsoft Windows**: `%PROGRAMDATA%\migasfree-client\migasfree.conf` (e.g., `C:\ProgramData\migasfree-client\migasfree.conf`).

> **TIP:** It is possible to override the configuration file path at any time by defining the `MIGASFREE_CONF` environment variable prior to invoking client commands.

#### Directives in the [client] Section

The primary `[client]` section contains the following operational directives:

| Parameter              | Technical Description                                                                                                                                                                                                         |
|------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Server`               | Address of the migasfree server. Supports simple format (`migasfree.example.com`, where HTTPS is assumed), full URL (`https://migasfree.example.com:8443`), or HTTP for development.  *(Default: `https://localhost`)*. |
| `Project`              | Name of the deployment project. If unspecified, the client auto-detects the base OS distribution and version (e.g., `Debian-12` or `Ubuntu-24.04`).  *(Autodetected)*.                                                        |
| `Auto_Update_Packages` | When enabled (`True`), the client automatically updates packages during the regular synchronization process (`migasfree sync`).  *(Default: `True`)*.                                                                   |
| `Manage_Devices`       | Enables automatic management and configuration of peripheral devices and printers on the computer.  *(Default: `True`)*.                                                                                                |
| `Upload_Hardware`      | Enables physical collection and upload of hardware inventory to the server.  *(Default: `True`)*.                                                                                                                       |
| `Computer_Name`        | Overrides the computer’s logical name in the migasfree database, regardless of the network hostname returned by `platform.node()`.  *(Default: OS Hostname)*.                                                                 |
| `Debug`                | Enables detailed execution logging and trace outputs in log files.  *(Default: `False`)*.                                                                                                                               |
| `Proxy`                | Address and port of the corporate HTTP proxy server (e.g., `192.168.1.100:8080`).  *(Default: none)*.                                                                                                                         |
| `Package_Proxy_Cache`  | Address and port of the local or branch package caching server (e.g., `192.168.1.101:3142` with *apt-cacher-ng*).  *(Default: none)*.                                                                                         |

#### Directives in the [packager] Section

This optional section stores packaging credentials for the `migasfree upload` command (or its `migasfree-upload` binary):

| Parameter   | Function                                                                                        |
|-------------|-------------------------------------------------------------------------------------------------|
| `User`      | User with packager permissions on the migasfree server.  *(Prompted via CLI if not specified)*. |
| `Password`  | Password of the packager user.  *(Prompted via CLI if not specified)*.                          |
| `Project`   | Default target project for package uploads.  *(Prompted via CLI if not specified)*.             |
| `Store`     | Software store where generated binaries will be placed.  *(Prompted via CLI if not specified)*. |

#### Complete Example of migasfree.conf

```ini
# /etc/migasfree.conf
[client]
Server = https://migasfree.acme.com
Project = Debian-12
Auto_Update_Packages = True
Manage_Devices = True
Upload_Hardware = True
Package_Proxy_Cache = 192.168.10.20:3142
Debug = False

[packager]
User = packager_admin
Project = Debian-12
Store = default
```

#### Environment Variables (MIGASFREE_\*)

`migasfree-client` allows overriding any configuration directive via environment variables. This capability is especially useful in containerized deployments, continuous integration (CI/CD) pipelines, or one-off command-line tests without modifying the system’s `migasfree.conf` file.

| Environment Variable                    | Directive and Purpose                                                                       |
|-----------------------------------------|---------------------------------------------------------------------------------------------|
| `MIGASFREE_CONF`                        | Overrides the absolute path to the `migasfree.conf` file.                                   |
| `MIGASFREE_CLIENT_SERVER`               | Equivalent to `[client] Server`. Server URL or FQDN.                                        |
| `MIGASFREE_CLIENT_PROJECT`              | Equivalent to `[client] Project`. Assigned project name.                                    |
| `MIGASFREE_CLIENT_COMPUTER_NAME`        | Equivalent to `[client] Computer_Name`. Logical name for the computer.                      |
| `MIGASFREE_CLIENT_AUTO_UPDATE_PACKAGES` | Equivalent to `[client] Auto_Update_Packages`. Automatic updates (`True` / `False`).        |
| `MIGASFREE_CLIENT_MANAGE_DEVICES`       | Equivalent to `[client] Manage_Devices`. Peripheral management (`True` / `False`).          |
| `MIGASFREE_CLIENT_UPLOAD_HARDWARE`      | Equivalent to `[client] Upload_Hardware`. Physical inventory submission (`True` / `False`). |
| `MIGASFREE_CLIENT_PROXY`                | Equivalent to `[client] Proxy`. HTTP proxy server (`host:port`).                            |
| `MIGASFREE_CLIENT_PACKAGE_PROXY_CACHE`  | Equivalent to `[client] Package_Proxy_Cache`. Cache proxy server (`host:port`).             |
| `MIGASFREE_CLIENT_DEBUG`                | Equivalent to `[client] Debug`. Detailed debug traces (`True` / `False`).                   |
| `MIGASFREE_PACKAGER_USER`               | Equivalent to `[packager] User`. Packager user for uploading.                               |
| `MIGASFREE_PACKAGER_PASSWORD`           | Equivalent to `[packager] Password`. Packager user password.                                |
| `MIGASFREE_PACKAGER_PROJECT`            | Equivalent to `[packager] Project`. Target project for packaging.                           |
| `MIGASFREE_PACKAGER_STORE`              | Equivalent to `[packager] Store`. Target store for uploaded packages.                       |

##### Precedence Order

When a parameter is defined across multiple sources, the client applies the following resolution order (highest to lowest priority):

1. **Environment variables** (highest priority, override any other value).
2. **Command-line arguments** (parameters passed directly to the CLI).
3. **Configuration file** (directives read from `migasfree.conf`).
4. **Internal default values** (fallback mechanism in the absence of configuration).

```bash
# Ejemplo: Sincronización puntual contra un servidor de pruebas en modo debug
sudo MIGASFREE_CLIENT_SERVER=https://test.migasfree.org MIGASFREE_CLIENT_DEBUG=True migasfree sync

# Ejemplo: Subida automatizada de paquetes en un pipeline de CI/CD
MIGASFREE_PACKAGER_USER=ci_bot MIGASFREE_PACKAGER_PASSWORD=secret migasfree upload -f pkg.deb
```

> **TIP:** **Debug without leaving clutter on disk**: whenever you need to investigate a one-off issue on a machine, run `sudo MIGASFREE_CLIENT_DEBUG=True migasfree sync` in your terminal instead of editing `/etc/migasfree.conf`. That way you avoid leaving `Debug = True` enabled and filling up the disk with logs.

#### Data Paths and System Logs

The client keeps its working directories and logs organized by platform:

| Item               | System Storage Paths                                                                                                           |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------|
| Log file           | **GNU/Linux**: `/var/tmp/migasfree.log`; **Windows**: `%WINDIR%\temp\migasfree.log`                                    |
| Software inventory | **GNU/Linux**: `/var/tmp/installed_software.txt`; **Windows**: `%PROGRAMDATA%\migasfree-client\installed_software.txt` |
| Machine attributes | **GNU/Linux**: `/var/tmp/computer_traits.json`; **Windows**: `%PROGRAMDATA%\migasfree-client\computer_traits.json`     |
| mTLS certificates  | **GNU/Linux**: `/var/migasfree-client/mtls/`; **Windows**: `%PROGRAMDATA%\migasfree-client\mtls\`                      |

#### Scheduled Execution with systemd

On servers or headless machines (where `migasfree-play` does not run), you can automate synchronization without a GUI by configuring a systemd service and timer:

```ini
# /etc/systemd/system/migasfree-sync.timer
[Unit]
Description=Temporizador de sincronización periódica de migasfree

[Timer]
OnBootSec=5min
OnUnitActiveSec=2h
RandomizedDelaySec=10min
Persistent=true

[Install]
WantedBy=timers.target
```

Do not skip `RandomizedDelaySec`: it spreads requests across a random window (for example, 10 or 15 minutes) so thousands of machines booting at the same hour do not slam your production servers all at once.

#### Extension Points and Lifecycle Hooks

`migasfree-client` provides directories where you can drop executable scripts to extend client behavior at three key moments during synchronization:

- `/usr/share/migasfree-client/pre-sync.d/`: Scripts executed before connecting to the migasfree server.
- `/usr/share/migasfree-client/post-sync.d/`: Scripts executed after completing synchronization and package installation or removal.
- `/usr/share/migasfree-client/events.d/`: Scripts that only run when some piece of data or attribute (*trait*) of the machine changes compared to the previous synchronization (for example, if the user, network, or tag changes).

##### Structure and Variables in events.d

Upon detecting a characteristic change, the client generates two context files in `/usr/share/migasfree-client/events.d/` and searches for scripts in the subfolder matching the modified prefix:

```text
/usr/share/migasfree-client/events.d/
├── .env                     # Variables del estado actual y previo
├── .json                    # Diferencias en formato JSON (diff)
└── USR/                     # Subcarpeta para eventos del prefijo USR
    └── notify-profile.sh    # Script ejecutable
```

The `.env` file exposes two variables for each characteristic:

- `TRAIT_<PREFIX>`: Contains the current value assigned after synchronization (e.g., `TRAIT_USR="teacher"`).
- `BEFORE_TRAIT_<PREFIX>`: Stores the value it held before synchronization (e.g., `BEFORE_TRAIT_USR="alumn"`).

Reactive Bash script example (`events.d/USR/notify-profile.sh`):

```bash
#!/bin/bash
# Cargar las variables de entorno del evento
source /usr/share/migasfree-client/events.d/.env

# Reaccionar si el usuario asignado al puesto ha cambiado
if [ "$TRAIT_USR" != "$BEFORE_TRAIT_USR" ]; then
    logger -t migasfree-event "Usuario cambiado: $BEFORE_TRAIT_USR -> $TRAIT_USR"
    # Ejecutar acciones operativas locales (ej. notificar en el escritorio o recargar un demonio)
fi
```

> **NOTE:** Scripts within these directories are executed in alphanumeric order. If a script in `pre-sync.d` exits with an error code, synchronization terminates immediately to preserve workstation integrity.
> **WARNING:** **Keep your hooks fast and time-bounded**: if a script in `pre-sync.d` hangs waiting on the network or a locked resource, it will freeze every scheduled sync on that machine. Write them idempotent, brief, and guarded with timeouts.

### migasfree-play (Client Settings)

migasfree-play is the desktop graphical application that allows users to install software and devices from the catalog without needing superuser privileges.

#### Integration and Environment Variables

migasfree-play requires no complex manual configuration: it automatically discovers the server and project via the local client (`migasfree.conf`). For testing or dev environments, it supports the following environment variables:

| Variable               | Purpose                                                                                            |
|------------------------|----------------------------------------------------------------------------------------------------|
| `MFP_USER`             | Technical user to authenticate against the catalog REST API.  *(Default: `migasfree-play`)*. |
| `MFP_PASSWORD`         | Technical user password for access.  *(Default: `migasfree-play`)*.                          |
| `MFP_EXECUTIONS_LIMIT` | Simultaneous operations limit in the graphical execution queue.  *(Default: `5`)*.           |
| `MFP_QUASAR_PORT`      | Quasar/Vite development server port.  *(Default: `9999`)*.                                   |

### migasfree-agent (Client Settings)

`migasfree-agent` is the background service responsible for establishing secure TCP tunnels over WebSocket with the relay server, allowing remote assistance to computers behind firewalls or NAT without opening ports or needing a public IP.

#### Zero Configuration and mTLS Reuse

To spare you per-machine maintenance, `migasfree-agent` **has no configuration file of its own**:

1. **Auto-discovery**: Upon startup, it queries client configuration (via `migasfree conf` and `migasfree info`) to obtain the server, computer ID (CID), and project.
2. **mTLS certificate reuse**: Automatically uses certificates issued in `/var/migasfree-client/mtls/` (or `%PROGRAMDATA%\migasfree-client\mtls\` on Windows) to establish the encrypted and authenticated tunnel.
3. **Multiplexed services without inbound port forwarding**: Multiplexes local support services over the outbound secure tunnel: **SSH** (port 22), **VNC** (port 5900), and **RDP** (port 3389). Since it is an outbound connection initiated by the agent towards the server (HTTPS/WSS traffic), no incoming open ports or port forwarding rules are needed on the workstation firewall or router.
4. **Restricted remote execution**: In addition to TCP tunnels, the agent only allows remote execution of the `migasfree` binary (without *shell* interpretation, blocking any other command or chaining with `;`, `&&`, or `|`).

With both server and endpoint finely tuned, you now hold the complete parameter reference to operate migasfree at any scale with confidence.

You can keep exploring practical use cases in the Cookbook, automate workflows with the REST API and AI Integration, check the CLI Reference, or review definitions in the Glossary.

## Cookbook

> What we have to learn to do, we learn by doing.
> — Aristotle

This annex brings together a catalog of practical recipes to guide you through solving real-world scenarios, showing how to combine the various migasfree building blocks.

Although not an exhaustive catalog, these recipes provide the necessary mental and practical framework to approach systems management. To tackle them successfully, keep two key principles in mind:

- **Keep projects to a minimum**: Even though each recipe mentions a specific project, in real environments it is best to limit the number of projects to one per base distribution (such as Ubuntu 24.04 or Windows 11). Diversification by site, classroom, or department should be handled dynamically through **Attributes** and **Formulas**.
- **Follow a three-phase methodology**:
  1. **Client research**: First solve and validate the requirement on a test machine by identifying the affected commands and files.
  2. **Packaging**: Automate the solution by packaging it (as software or a formula) in the migasfree repository.
  3. **Deployment**: Design the server-side strategy by defining the targets (attributes and formulas) and execution schedule.

A final note: researching and packaging software takes time. Artificial Intelligence is an excellent ally to speed up both phases; take advantage of it without hesitation, while always ensuring full understanding and control over what you execute.

### Firefox ESR

- **Objective**: Ensure that all workstations have Firefox ESR configured with corporate bookmarks, telemetry disabled, and mandatory security extensions (such as uBlock Origin), without allowing the user to disable them.

  > **TIP:** You can copy and paste this objective directly into an AI agent: it will generate the appropriate `policies.json` file instantly. If anything fails or your Firefox version differs, describe the issue in the *prompt* and the AI will quickly adjust the structure.

- **Implementation with migasfree**:
  1. **Generating the policy file**: We create the browser’s `policies.json` file:

     ```json
     {
       "policies": {
         "DisableTelemetry": true,
         "DisableFirefoxStudies": true,
         "EnableTrackingProtection": {
           "Value": true,
           "Locked": true
         },
         "Bookmarks": [
           {
             "Title": "Portal del Empleado",
             "URL": "https://portal.acme.com",
             "Placement": "toolbar"
           }
         ],
         "ExtensionSettings": {
           "uBlock0@raymondhill.net": {
             "installation_mode": "force_installed",
             "install_url": "https://addons.mozilla.org/firefox/downloads/latest/ublock-origin/latest.xpi"
           }
         }
       }
     }
     ```

  2. **Packaging**: Create the `acme-firefox-policy_1.0_all.deb` package including this file so it gets installed at `/usr/lib/firefox-esr/distribution/policies.json`. Rely on what you learned in Chapter 7, where we created the `acme-test-files` package (or ask an AI agent to use `acme-test-files` as a base to generate it for you, but always make sure to understand its inner workings).
  3. **Release and deployment**: Upload the package to the server (`migasfree upload`) and assign it to the base deployment for all computers (`SET-All Systems`). On the next synchronization, all browsers will apply the policy in a unified and immutable manner.

  > **NOTE:** Keeping your package sources in Git (GitLab, GitHub, or similar) pays off from day one: you always know who changed what and when, you can undo a mistake in seconds, and it makes teamwork effortless. Later on, it will also let you automate building and uploading the package to several migasfree projects every time you release a new version.

### External Source Deployments

Common production configurations for external sources:

#### Configuration examples for external-source deployments

| Deployment                | Base URL / Suite / Components                                                                        | Frozen   | Options / Notes                                       |
|---------------------------|------------------------------------------------------------------------------------------------------|----------|-------------------------------------------------------|
| **Ubuntu Noble Base**     | `http://es.archive.ubuntu.com/ubuntu` | `noble` | `main restricted universe; multiverse`          | Yes      | `[arch=amd64]`                                        |
| **Ubuntu Noble Security** | `http://es.archive.ubuntu.com/ubuntu` | `noble-security` | `main restricted universe; multiverse` | No       | `Expiration: 1440` min, `[arch=amd64]`                |
| **Debian Bookworm Base**  | `http://deb.debian.org/debian` | `bookworm` | `main contrib non-free non-free-firmware`              | Yes      | `[arch=amd64]`                                        |
| **PPA Launchpad**         | `https://ppa.launchpadcontent.net/<author>/<ppa>/ubuntu` | `noble` | `main`                          | Yes      | `[arch=amd64]`                                        |
| **Fedora Base (RPM)**     | `https://download.fedoraproject.org/pub/fedora/linux/releases` | `40` |; `Everything/x86_64/os`   | Yes      | `gpgcheck=1` and `gpgkey=file:///etc/pki/rpm-gpg/...` |
| **Alpine Linux (APK)**    | `https://dl-cdn.alpinelinux.org/alpine` | `v3.20` | `main community`                                 | Yes      | —                                                     |
| **Federated source**      | `http://<central-server>/public/<project>/stores/<store>` | `<central-deployment>` | `PKGS`          | Yes      | Link between central server and remote site           |

### Printers

- **Objective**: Ensure that any computer (laptop or desktop) automatically installs the `PRN-555` laser printer upon connecting to network segment `192.168.3.0/27`.
- **Implementation with migasfree**:
  1. **Formula**: The default server formula `Network` works out of the box. When a computer connected to this segment synchronizes, the server automatically assigns it the `NET-192.168.3.0/27` attribute. We do not need to do anything here.
  2. **Association**: In **Devices > Devices**, edit printer `PRN-555` and, under its **Logical devices** section, assign the **Attribute** `NET-192.168.3.0/27` to the desired capabilities (e.g., Black/White and Duplex).
  3. **Automatic convergence**: Upon booting any computer, the migasfree client synchronizes, detects membership in the network segment, and installs the printer with its drivers and CUPS queues instantly, without technical intervention. If the computer later connects to another segment, that printer will be magically uninstalled.

  > **NOTE:** We achieved the objective by associating only the essential elements (the printer with the network segment), without having to craft complex rules or manual scripts. With migasfree you focus on the what, not the how.

### Zero-Day

- **Objective**: Following the publication of a critical vulnerability with an active exploit (*Zero-Day*) in OpenSSH ([RegreSSHion](https://www.qualys.com/2024/07/01/cve-2024-6387/regresshion.txt) - CVE-2024-6387, affecting versions **8.5p1 to 9.7p1**), automatically detect vulnerable computers and apply the urgent mitigation (`LoginGraceTime 0` in `sshd_config`).

- **Implementation with migasfree**:
  1. **Packaging the mitigation**: As a temporary workaround while the distribution releases the patched version, we create the package `acme-cve-2024-6387_1.0_all.deb`. It simply includes the file `/etc/ssh/sshd_config.d/00-cve-2024-6387.conf` in the package. Its contents will be:

     ```text
     LoginGraceTime 0
     ```

     In the package’s post-installation script (`postinst`), we restart the `sshd` service so the new configuration takes effect immediately. Keep in mind that `LoginGraceTime 0` is a temporary emergency mitigation: removing the authentication timeout can make connection exhaustion (*DoS*) easier if the SSH port is exposed directly to the Internet, so remove it as soon as you apply the patched OpenSSH release.

  2. **Detection formula**: We add a formula that evaluates the `openssh-server` package version on the client and creates the attribute `CVE-2024-6387` if found within the affected range:

     ```python
     import re
     from migasfree_client.utils import get_package_version

     version = get_package_version("openssh-server")[0]
     if version:
         match = re.search(r'(\d+)\.(\d+)p\d+', version)
         if match:
             ver = (int(match.group(1)), int(match.group(2)))
             if (8, 5) <= ver < (9, 8):
                 print('2024-6387~Vulnerable a RegreSSHion')
                 exit()

     print("None")
     ```

  3. **Deployment**: We upload the package to the server and create a deployment configuring the following parameters:
     - **Name**: `CVE-2024-6387`
     - **Project**: The one corresponding to our environment.
     - **Included attributes**: `CVE-2024-6387` (this indicates who is affected).
     - **Source**: Internal
     - **Available packages**: `acme-cve-2024-6387_1.0_all.deb` (to release the package).
     - **Packages to install**: `acme-cve-2024-6387` (to enforce its installation).
  4. **Synchronization**: We trigger the synchronization command from the web management console to the entire fleet. Only vulnerable workstations will apply the vaccine and restart `sshd` in real time.
  5. **Disabling**: Once the base distribution publishes the new package with the vulnerability fixed, the **Deployment** and **Formula** can be disabled to prevent unnecessary resource usage on both clients and server.

  > **NOTE:** By combining version detection formulas with the attribute assignment engine, you avoid modifying immune machines while maintaining precise control and traceability.

### Hardware Inventory (SSD vs. HDD)

- **Objective**: Obtain accurate fleet information by identifying which computers have solid-state drives (SSD) and which still retain rotational mechanical drives (HDD) to plan hardware renewal campaigns.
- **Implementation with migasfree**:
  1. **Inspection formula**: In **Configuration > Formulas**, we create a **List Class** formula named `Store` with prefix `STR` that inspects the computer’s disks and returns detected components separated by commas:

     ```python
     import glob
     import os

     disks = set()
     for disk in glob.glob('/sys/block/sd*') + glob.glob('/sys/block/nvme*'):
         # Ignorar dispositivos virtuales o bucles
         if os.path.exists(f'{disk}/queue/rotational'):
             try:
                 with open(f'{disk}/queue/rotational') as f:
                     if f.read().strip() == '1':
                         disks.add('HDD~Disco Mecánico')
                     else:
                         disks.add('SSD~Disco Estado Sólido')
             except OSError:
                 pass

     print(' , '.join(sorted(disks)))
     ```

  2. **Automatic inventory**: On the next synchronization, migasfree will automatically assign the corresponding attributes to the computer (e.g., if a machine has an SSD for the system and a secondary HDD for data, it will receive both attributes simultaneously).
  3. **List export**: Getting the exact list of computers still running mechanical drives is as simple as navigating to **Data > Attributes**, editing the `STR-HDD` attribute, opening its **Related Computers**, and exporting the result to a CSV file to work with it in a spreadsheet.
  4. **Completion and cleanup**: Once the SSD replacement campaign is completed, the **Formula** can be disabled on the server to prevent unnecessary resource consumption during client synchronizations.

  > **NOTE:** By configuring the formula as **List Class**, the migasfree backend splits the comma-separated string returned by the script and increments/assigns each attribute independently. This allows recording hybrid configurations (SSD + HDD) cleanly and declaratively, facilitating quick list exports for decision making.
  > **TIP:** **Alternative with Artificial Intelligence and MCP**: Since the hardware inventory already resides in the migasfree database, a quick alternative is to ask an AI agent equipped with the migasfree MCP server directly. The assistant will generate and execute the appropriate SQL query in real time, returning the list to you without needing to create formulas.

### Proactive Health Diagnostics

- **Objective**: Proactively detect computers experiencing degradation in physical storage (disk S.M.A.R.T. attributes) before the user suffers data loss or service disruption, automatically notifying technical support.
- **Implementation with migasfree**:
  1. **Diagnostic script**: In **Configuration > Fault definitions**, we create a new definition named `Storage Health`. In the code field, we enter a Python script that audits disk S.M.A.R.T. counters:

     ```python
     import glob
     import os
     import subprocess

     # Comprobación S.M.A.R.T. en todos los discos físicos SATA/SAS/NVMe
     disks = sorted(glob.glob('/dev/sd[a-z]') + glob.glob('/dev/nvme[0-9]n[0-9]'))
     for dev in disks:
         try:
             res = subprocess.run(
                 ['smartctl', '-H', dev],
                 capture_output=True,
                 text=True
             )
             output = res.stdout + res.stderr
             if 'FAILED!' in output or 'CRITICAL' in output:
                 print(
                     f"ALERTA CRÍTICA: El disco {dev} reporta fallos S.M.A.R.T. inminentes. "
                     "Acción: Programar sustitución física de la unidad de inmediato."
                 )
         except FileNotFoundError:
             break
     ```

  2. **Recipients and scope configuration**: We constrain execution by adding the included attribute `PLT-Linux`. Optionally, we assign the fault to the user profile group `Computer Checker` so that alerts reach the support technicians’ dashboard.
  3. **Silent evaluation and automatic alerting**: On each periodic synchronization, the client runs the test transparently:
     - If everything works correctly (exit code 0 and empty output), no alert is generated.
     - If an anomaly is detected, the script’s printed output is transmitted to the server, where it is logged under **Data > Faults** and increments the web console alert counter in real time.

  > **NOTE:** Unlike formulas (which classify computers by assigning them attributes), **Fault definitions** are designed to notify anomalies proactively. If the test passes, they generate no noise; if it fails, they immediately alert technicians indicating the root cause and suggested corrective action.

### CPU Power Classification

- **Goal**: Measure each computer’s real CPU power in a fraction of a second (using all its cores) and automatically classify it into four tiers (obsolete, low, medium, or high). That way you can spot which machines urgently need replacing and assign lightweight desktops (such as XFCE or LXDE) only to hardware with tighter specs.
- **Implementation with migasfree**:
  1. **Formula Script**: In **Configuration > Formulas**, create a new formula named `CPU Power (Tier)`. Assign the attribute prefix `CPU` and select the Python type or interpreter. In the code field, enter the following script:

     ```python
     import multiprocessing
     import os
     import time

     def worker(iterations):
         count = 0
         for i in range(iterations):
             count += i * i
         return count

     def calculate_cpu_tier():
         cores = os.cpu_count() or 1
         # Ráfaga calibrada ultracorta (~0,05 s) por núcleo
         iters_per_core = 300_000

         start = time.perf_counter()
         with multiprocessing.Pool(processes=cores) as pool:
             pool.map(worker, [iters_per_core] * cores)
         elapsed = time.perf_counter() - start

         if elapsed <= 0:
             return 'UNKNOWN'

         # Puntuación global: operaciones totales / tiempo transcurrido normalizado
         total_ops = iters_per_core * cores
         score = int(total_ops / elapsed / 10_000)

         # Clasificación por nivel de rendimiento
         if score < 2000:
             return 'OBSOLETE'
         elif score < 5000:
             return 'LOW'
         elif score < 12000:
             return 'MEDIUM'
         else:
             return 'HIGH'

     tier = calculate_cpu_tier()
     print(tier)
     ```

  2. **Evaluation and Result**: During the next synchronization, each client will measure the aggregate power of all its cores in an imperceptible fraction of a second and return the resulting value. migasfree will transparently assign one of the following mutually exclusive attributes:
     - `CPU-OBSOLETE`: Workstations with very old processors or insufficient performance, prioritized for replacement in hardware renewal plans (easy to spot on TDA maps).
     - `CPU-LOW`: Entry-level tier (light office work, kiosks, or thin clients with lightweight desktops such as LXDE or XFCE).
     - `CPU-MEDIUM`: Standard corporate tier capable of running modern desktop environments and productivity suites smoothly.
     - `CPU-HIGH`: High-performance machines for development, local virtualization, or multimedia design.
  3. **Optional wrap-up**: Once the initial fleet census is complete, it is good practice to disable this formula (and re-enable it only occasionally after new purchases) so you do not run the load test on every daily sync.

  > **TIP:** **Practical use in TDA maps**: If you use **TDA** maps (see Chapter 19), filtering the graphs by `CPU` lets you see at a glance whether the computers that fail most often or take longest to synchronize match the oldest processors. On top of that, the `CPU-OBSOLETE` and `CPU-LOW` attributes give you an immediate, objective criterion to justify which workstations should be replaced first.

### Automated Packaging with GitLab CI/CD

- **Objective**: Automate reproducible builds and uploads of corporate packages to multiple migasfree v5 projects (for example, `AZL-22` and `AZL-24`) whenever a new Git version tag is pushed, avoiding manual local builds.
- **Implementation with migasfree**:
  1. **Pipeline definition (`.gitlab-ci.yml`)**: Each package repository declares two stages (`build` and `upload`) triggered only when creating a Git tag via `rules`:

     ```yaml
     # File: .gitlab-ci.yml

     variables:
       _USER: "builduser"
       _PATH: /home/$_USER/$CI_PROJECT_NAME

     stages:
       - build
       - upload

     .build_template: &build_def
       stage: build
       script:
         - useradd -m $_USER
         - mkdir -p $_PATH
         - mv * $_PATH
         - pushd $_PATH
         - su -c "/usr/bin/debuild --no-tgz-check -us -uc" $_USER
         - popd
         - mv /home/$_USER/*.deb .
       artifacts:
         expire_in: 1 day
         paths:
           - ./*.deb
       rules:
         - if: $CI_COMMIT_TAG

     build-job-azlinux22:
       <<: *build_def
       image: registry.acme.com:5000/azlinux22:dev

     upload-job-azlinux22:
       image: registry.acme.com:5000/azlinux22:dev
       stage: upload
       script:
         - MIGASFREE_PACKAGER_PROJECT=AZL-22 migasfree upload -f *.deb
       needs:
         - build-job-azlinux22
       rules:
         - if: $CI_COMMIT_TAG

     build-job-azlinux24:
       <<: *build_def
       image: registry.acme.com:5000/azlinux24:dev

     upload-job-azlinux24:
       image: registry.acme.com:5000/azlinux24:dev
       stage: upload
       script:
         - MIGASFREE_PACKAGER_PROJECT=AZL-24 migasfree upload -f *.deb
       needs:
         - build-job-azlinux24
       rules:
         - if: $CI_COMMIT_TAG
     ```

  2. **v5 build image (`Dockerfile`)**: The build image starts from the project base distribution and installs Debian packaging tools together with `migasfree-client` v5:

     ```Dockerfile
     # File: Dockerfile (azlinux24:dev)

     FROM ubuntu:noble

     ENV DEBIAN_FRONTEND="noninteractive"
     ENV USER="root"

     RUN apt-get update \
        && apt-get install -y devscripts gcc build-essential debhelper dh-python git \
           ca-certificates python3-pip \
        && pip3 install --break-system-packages --no-cache-dir migasfree-client \
        && rm -rf /var/lib/apt/lists/*
     ```

  > **NOTE:** Configure `MIGASFREE_CLIENT_SERVER`, `MIGASFREE_PACKAGER_USER`, and `MIGASFREE_PACKAGER_PASSWORD` as protected and masked variables under **Settings > CI/CD > Variables** in GitLab (and remember to update the corporate CA in the image if your server uses custom certificates).

## REST API

> Automation is not just about doing things faster, but about making them reliable, repeatable, and scalable.
> — Anonymous.

The REST API exposed by the `core` service constitutes migasfree’s most powerful programmatic interface. Through it, you can query inventory status, manage deployment policies, assign attributes, and automate any integration with third-party corporate systems (such as ticketing tools, CMDBs, or monitoring systems).

This annex describes authentication mechanisms, the structure of requests and responses, and complete practical examples in Bash (using `curl` and `jq`) and Python.

### Token-Based Authentication

To consume the API securely from external scripts or applications, migasfree uses user *token* authentication. Each request must include the `Authorization` HTTP header in the format:

```text
Authorization: Token <tu_token_secreto>
```

> **NOTE:** In addition to the traditional static token (`POST /token-auth/` with `Authorization: Token <token>`, ideal for scripts and `cron` jobs), the v5 API also supports **JWT** (`POST /token-auth-jwt/` by sending the `Authorization: Bearer <jwt>` header), designed for applications or integrations that prefer short-lived temporary tokens.

#### Obtaining the Access Token

There are two ways to obtain an API token:

1. **From the web management console**: By accessing your user profile in the web interface (`console`) and viewing or generating the API key (*API Token*).
2. **Via an HTTP request to the authentication endpoint**:

   ```bash
   curl -X POST https://<FQDN>/token-auth/ \
     -H "Content-Type: application/json" \
     -d '{"username": "tu_usuario", "password": "tu_password"}'
   ```

   The response will return a JSON object containing the access token:

   ```json
   {
     "token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"
   }
   ```

> **WARNING:** **Token security and rotation in production**

An API token inherits the exact RBAC permissions of its user and **does not expire automatically**. To avoid permanent exposures in integrations and CI/CD pipelines:

- Issue tokens on dedicated least-privilege service accounts (for example, `Reader` for inventory queries or `Packager` to automate uploads), never on the cluster superuser.
- Inject the token through secret variables in your CI/CD environment or secrets manager, never hardcoded in plaintext inside scripts in Git.
- Schedule periodic rotation (regenerating the key under *Configuration > User Profiles*) and immediately revoke or disable the user upon any leak or staff turnover.
- Always validate the server TLS certificate in production by passing the corporate CA (`--cacert` in `curl` or `verify=CA_CERT` in `requests`), as shown in the examples below. Avoid `curl -k` or `verify=False` outside one-off lab tests (see the operational threat model in Chapter 20).

### Interactive Exploration with Swagger / OpenAPI

The migasfree server incorporates an interactive documentation interface based on OpenAPI (Swagger). To explore it, open in your browser:

> `https://<FQDN>/docs/` (or access it from `https://<FQDN>/status` and click on **core**).

This interactive interface is an indispensable tool for development and programming integrations. Through it, developers can:

- **Perform live tests**: Execute real HTTP requests directly against the server from the browser to understand the JSON response structure.
- **Inspect data schemas**: Learn field data types, mandatory fields, and expected formats.
- **Debug status codes**: Become familiar with success responses (200, 201) and common errors (400 Bad Request, 401/403 Auth, 404 Not Found).
- **Copy payloads**: Obtain ready-to-use JSON templates for `POST` or `PUT` requests in external scripts.

If you integrate AI assistants during development, see MCP Annex to connect them directly to the live API schema and database.

### API Structure and Conventions

- **Format**: All responses and payloads are exchanged in JSON format (`Content-Type: application/json`).
- **Pagination**: Resource lists accept the `limit` and `offset` query parameters to paginate large volumes of data:

  ```text
  https://<FQDN>/api/v1/token/computers/?limit=50&offset=100
  ```

- **Search and filtering**: Most endpoints support text searches via the `search` parameter (e.g., `?search=laptop-ventas`) and direct field filters (e.g., `?project=ACME-1` or `?status=assigned`).

### Main Resources

The most commonly used endpoints for automated administration are:

- **`/api/v1/token/computers/`**: Query and manage computer inventory (hostname, IP, hardware, last synchronization timestamp, assigned attributes, etc.).
- **`/api/v1/token/attributes/`**: Creation and query of attributes (tags, logical formulas, and membership criteria).
- **`/api/v1/token/deployments/`**: Definition of package deployment policies and computer assignment rules.
- **`/api/v1/token/packages/`**: Catalog of software packages available in repositories.
- **`/api/v1/token/projects/`**: Projects and distributions managed by the server.

### Practical Examples

#### Example 1: Querying Computers via Bash and curl

The following Bash script queries the list of registered computers and extracts their name, status, and last synchronization date by processing the JSON output with `jq`:

```bash
#!/usr/bin/env bash
set -euo pipefail

FQDN="migasfree.acme.com"
CA_CERT="/usr/local/share/ca-certificates/ca-${FQDN}.crt"
TOKEN="${MIGASFREE_API_TOKEN:?Define MIGASFREE_API_TOKEN antes de ejecutar}"

curl -s --cacert "${CA_CERT}" \
  -H "Authorization: Token ${TOKEN}" \
  -H "Content-Type: application/json" \
  "https://${FQDN}/api/v1/token/computers/?limit=20" \
  | jq -r '.results[] | "\(.id)\t\(.name)\t\(.status)\t\(.sync_end_date)"'
```

You will get output similar to this:

```text
1   debian13        assigned        2026-08-24T12:57:02.792475+02:00
2   mci-builder     assigned        2026-08-21T10:30:19.336690+02:00
```

#### Example 2: Automation and Pagination in Python

The following Python script uses the `requests` library while validating the CA certificate and automatically iterates through every page (`next`) to list the full inventory:

```python
import os
import requests

FQDN = "migasfree.acme.com"
CA_CERT = f"/usr/local/share/ca-certificates/ca-{FQDN}.crt"
TOKEN = os.environ["MIGASFREE_API_TOKEN"]
url = f"https://{FQDN}/api/v1/token/computers/?limit=100"

headers = {
    "Authorization": f"Token {TOKEN}",
    "Content-Type": "application/json",
}

computers = []
while url:
    response = requests.get(url, headers=headers, verify=CA_CERT, timeout=15)
    response.raise_for_status()
    data = response.json()
    computers.extend(data.get("results", []))
    url = data.get("next")

print(f"Total computers retrieved: {len(computers)}")
for pc in computers:
    print(f"- ID: {pc.get('id')} | Name: {pc.get('name')} | Status: {pc.get('status')}")
```

You will get output similar to this:

```text
Total computers retrieved: 2
- ID: 1 | Name: debian13 | Status: assigned
- ID: 2 | Name: mci-builder | Status: assigned
```

#### Example 3: JWT Authentication and Modifying a Computer (PATCH)

When you prefer short-lived temporary tokens (JWT) and need to modify a resource—for example, changing a broken computer’s status to *In repair* or assigning tags to it—you can combine `POST /token-auth-jwt/` with `PATCH`:

```bash
#!/usr/bin/env bash
set -euo pipefail

FQDN="migasfree.acme.com"
CA_CERT="/usr/local/share/ca-certificates/ca-${FQDN}.crt"
CID="42"

# 1. Obtener un token JWT de corta duración
JWT=$(curl -s --cacert "${CA_CERT}" -X POST \
  -H "Content-Type: application/json" \
  -d "{\"username\": \"${MIGASFREE_USER}\", \"password\": \"${MIGASFREE_PASS}\"}" \
  "https://${FQDN}/token-auth-jwt/" | jq -r '.access // .token')

# 2. Actualizar el estado del equipo y asignarle etiquetas (IDs de atributo)
curl -s --cacert "${CA_CERT}" -X PATCH \
  -H "Authorization: Bearer ${JWT}" \
  -H "Content-Type: application/json" \
  -d '{"status": "in repair", "tags": [12, 18]}' \
  "https://${FQDN}/api/v1/token/computers/${CID}/" | jq '{id, name, status, tags}'
```

If you want to run ad-hoc natural-language queries without writing code, check out the AI Integration annex. To fine-tune network security or registration policies on the server, see Server Settings.

## AI Integration

> Artificial intelligence is the new electricity.
> — Andrew Ng

In Chapter 10 (Stack) we introduced the `mcp-server` service, the platform component that implements the open [Model Context Protocol](https://modelcontextprotocol.io/) (MCP) standard. Through it, artificial intelligence assistants (such as Antigravity, Claude Desktop, or Cursor) can query the fleet securely and in natural language. This annex details the capabilities exposed by the server, the steps to connect an assistant, and a collection of practical, ready-to-use queries.

### MCP Server Capabilities

The MCP server exposes three fundamental protocol primitives: **tools**, **resources**, and **instruction templates** (*prompts*).

#### Tools (AI Integration)

Tools allow the AI agent to perform dynamic queries against the infrastructure:

- **db_query**: Executes arbitrary SQL `SELECT` queries directly against the migasfree PostgreSQL database. The server strictly validates that the statement is read-only and enforces the restrictions of the `mcp_ro` role.
- **read_doc**: Compatibility tool for clients that do not support direct reading of MCP resources. Allows querying or listing server technical documents (such as database schemas, architecture, or API specifications).

#### Resources

Resources provide live documentation and continuous technical context to language models via URI schemes (`<STACK>://docs/...`):

- **documentation_index.md**: Master index of available technical documentation.
- **db_schema.md**: Complete relational structure of the database (tables, columns, data types, and foreign keys).
- **migasfree-user-manual.md**: Official user manual converted to Markdown.
- **migasfree_architecture.md**: Technical description of service architecture and data flow.
- **github_repositories.md**: Catalog of all official repositories in the migasfree ecosystem.
- **api_core.md** and **api_manager.md**: OpenAPI specifications for server REST interfaces.
- **faq.md**: Troubleshooting guide and frequently asked questions about the platform.

#### Instruction Templates (*Prompts*)

The server includes predefined templates that guide the assistant through common management tasks:

- **analyze_fleet**: Performs a comprehensive fleet analysis (distribution by status, assigned projects, recent activity, and unsynchronized computers).
- **find_sync_errors**: Diagnoses errors and disruptions in workstation synchronizations.
- **query_builder**: Assists in crafting accurate SQL queries from natural language questions.

### Connecting from MCP Clients

Because MCP is an open standard built on **SSE** (*Server-Sent Events*) transport, you can connect any compatible client or assistant to the migasfree server in three steps:

1. **Enable network access in migasfree**: For security reasons, MCP server access is restricted to local connections (`127.0.0.1`) by default. To authorize connections from the machine running your MCP client, edit `stack.conf` and define the allowed IP address or CIDR range:

   ```python
   NETWORK_MCP = '192.168.1.50'  # O un rango CIDR como '192.168.1.0/24'
   ```

   Apply the changes to the cluster with:

   ```bash
   migasfree-swarm deploy
   ```

2. **Install the CA certificate (if using custom certificates)**: If the server uses a private CA rather than a public Let’s Encrypt certificate, install the CA on the host machine running your MCP client:

   ```bash
   sudo wget --no-check-certificate -O /usr/local/share/ca-certificates/ca-<FQDN>.crt https://<FQDN>/pool/install/ca-<FQDN>.crt
   sudo update-ca-certificates --fresh
   ```

   > **NOTE:** Since Node.js and Electron-based clients do not always consult the OS system certificate store by default, point Node.js to the certificate path using the `NODE_EXTRA_CA_CERTS` environment variable (e.g., in `~/.bashrc`):

   ```bash
   export NODE_EXTRA_CA_CERTS=/etc/ssl/certs/ca-certificates.crt
   ```

   In isolated lab environments or local testbeds without a public domain, you can use unencrypted HTTP (`http://<FQDN>/mcp/sse`), but in production you should always use HTTPS.

3. **Register the SSE endpoint in your MCP client**: Add the remote server definition to your client’s MCP configuration file (the URL field is usually named `url` or `serverUrl` depending on the tool):

   ```json
   {
     "mcpServers": {
       "migasfree": {
         "url": "https://<FQDN>/mcp/sse"
       }
     }
   }
   ```

   As a quick reference depending on your client:

   - **Antigravity**: add the entry above to `~/.gemini/config/mcp_config.json` (user-wide) or to `.agents/mcp_config.json` (project-only) using the `url` key (in earlier versions it was called `serverUrl`). If your client version no longer supports SSE connections directly and throws a connection error, you can use a local adapter like `mcp-remote` to bridge the server and the assistant.
   - **Claude Desktop, Cursor, or VS Code**: declare the server in its JSON MCP configuration file (typically `claude_desktop_config.json` or `mcp.json`) specifying SSE transport and the endpoint URL.
   - **Local and open-source clients** (such as Open WebUI, Continue, or MCP-compatible CLI clients): point to the same SSE endpoint backed by self-hosted models (for example, using Ollama or vLLM).

Once connected, the assistant will automatically have access to all server tools, resources, and prompt templates to query the fleet status in real time.

### Security, Privacy, and GDPR

Connecting a language model to your production database unlocks tremendous diagnostic capabilities, but it also requires sound security judgment. Before enabling `mcp-server` in a real environment, keep the difference between integrity and confidentiality firmly in mind:

- **What `mcp_ro` protects and what it does not**: The read-only PostgreSQL user prevents any accidental writes, alterations, or deletions on the platform. However, **it still lets the model read** the full inventory: computer names, IP addresses, authenticated users with their full names, installed software, and fault logs. Read-only guarantees integrity, not anonymization.
- **Cloud models vs. local (on-premise) models**: When you use a commercial cloud LLM, query results returned by `db_query` leave your network perimeter toward external providers. In public administrations, educational institutions, and organizations subject to **GDPR** (or frameworks such as Spain’s *Esquema Nacional de Seguridad* / ENS), follow three practical safeguards:
  1. **Prefer local models or private infrastructure**: If you need to query tables containing personal user data or sensitive internal topology, rely on local engines (Ollama, vLLM) or private deployments with contractual no-retention and no-training guarantees.
  2. **Apply data minimization**: Ask the assistant for aggregated queries, counts, and metrics grouped by project, package, or attribute rather than dumping nominal lists of users or IP addresses unless strictly necessary.
  3. **Lock down the perimeter with `NETWORK_MCP` and TLS**: Restrict `NETWORK_MCP` strictly to authorized administration IPs or subnets (never open it to `0.0.0.0/0` in production) and always enforce HTTPS with a valid certificate.

> **WARNING:** Having a read-only `mcp_ro` role does not anonymize data or prevent exfiltration to an external service. Review which tables and columns you expose before connecting a cloud model in GDPR-regulated environments.

### Use Cases and Natural Language Queries

Once the MCP server is connected, the AI assistant acts as a genuine analyst and expert co-pilot over the migasfree infrastructure. You can ask direct natural language questions without needing knowledge of SQL syntax, REST API calls, or internal database table schemas.

The language model queries context resources (such as `db_schema.md` or technical documentation), formulates the necessary read-only queries, executes them using `db_query`, and synthesizes answers into reports, tables, or actionable explanations.

Practical examples of what you can request span multiple operational domains:

- **Hardware audit and inventory**:
  - Show a list of computers with less than 16 GB of RAM.
  - What are the most common processor manufacturers and models in our computer fleet?
  - Identify computers that have more than one active network interface.
- **Software and deployment control**:
  - Which computers have the `nano` package installed and what version do they have?
- **Operational health and synchronization monitoring**:
  - Which computers haven’t synchronized with the server in over 30 days?
  - Analyze synchronization errors and failures recorded in the last 24 hours and summarize the main root causes.
  - Are there computers that started a synchronization but failed to finish it properly?
- **Segmentation, tags, and statistics**:
  - Generate a table showing the distribution of computers grouped by operating system, version, and architecture.
  - How many computers have the `FLV-LXDE` attribute assigned?
- **Documentation queries**:
  - Explain how migasfree works for a newcomer.
  - What does “fun with migasfree” say regarding a “fried egg”?
- **API queries**:
  - Which endpoint should I use to list projects, and what parameters does it accept?
  - Show an example using `curl` to authenticate via JWT token and query registered computers.
  - How is the JSON payload structured to create a new deployment via the API?
- **PostgreSQL database schema queries**:
  - Which tables store synchronization info and which foreign keys relate them to computers?
  - Describe the columns and data types of the computers table.
  - Which tables are related to hardware inventory?

#### End-to-End Examples: Question, SQL on `mcp_ro`, and Response

To see what happens under the hood when you ask a natural-language question, these two examples show the read-only SQL query the assistant runs via `db_query` and the summary it returns:

1. **Computers Not Synchronized for Over 30 Days**
   - **Question:**  *“Which assigned computers have not synchronized for over 30 days, grouped by project?”*
   - **SQL executed against `mcp_ro`:**

     ```sql
     SELECT p.name AS project,
            COUNT(*) AS stale_computers,
            MIN(c.sync_end_date) AS oldest_sync
     FROM client_computer c
     JOIN core_project p ON p.id = c.project_id
     WHERE c.status = 'assigned'
       AND c.sync_end_date < NOW() - INTERVAL '30 days'
     GROUP BY p.name
     ORDER BY stale_computers DESC;
     ```

   - **Assistant summary response:**

     ```text
     Se han detectado 14 equipos asignados sin sincronizar desde hace más de 30 días:
     - AZL-24: 9 equipos (última sincronización más antigua: 2026-09-14)
     - WIN-11: 5 equipos (última sincronización más antigua: 2026-10-02)
     ```

2. **Version Audit of a Specific Package**
   - **Question:**  *“How many computers have Firefox installed and which versions are currently running?”*
   - **SQL executed against `mcp_ro`:**

     ```sql
     SELECT pkg.version,
            COUNT(DISTINCT ph.computer_id) AS computers
     FROM client_packagehistory ph
     JOIN core_package pkg ON pkg.id = ph.package_id
     WHERE pkg.name = 'firefox-esr'
       AND ph.uninstall_date IS NULL
     GROUP BY pkg.version
     ORDER BY computers DESC;
     ```

   - **Assistant summary response:**

     ```text
     Distribución actual de firefox-esr en el parque:
     - 128.10.0esr-1~deb12u1: 412 equipos (96,5 %)
     - 128.8.0esr-1~deb12u1:   15 equipos (3,5 % — revisar errores de sincronización)
     ```

With these capabilities, the assistant becomes a co-pilot capable of auditing the fleet, explaining the platform, and drafting diagnostics on the fly. To see how this server is used in operational incident troubleshooting, see Chapter 22 (Observability).

## CLI Reference

> Make each program do one thing and do it well.
> — Doug McIlroy

Throughout the book, migasfree command-line tools are repeatedly invoked. This annex brings together the main subcommands and options of each utility into a single reference point, so you can resolve any doubts without having to reopen the chapter where they were introduced.

### migasfree-client (CLI Reference)

The `migasfree` client is the workstation convergence tool (see Chapter 16 (Client Environment)):

| Command                                                     | Description                                                                                     |
|-------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| `migasfree --help`                                          | Displays general help and available subcommands.                                                |
| `migasfree sync`                                            | Executes standard synchronization with the server (convergence cycle).                          |
| `migasfree --debug sync`                                    | Synchronizes while printing detailed traces on screen to diagnose issues.                       |
| `migasfree sync --force-upgrade`                            | Forces package upgrades ignoring the `Auto_Update_Packages` setting.                            |
| `migasfree sync --hardware`                                 | Selectively synchronizes the hardware inventory subsystem.                                      |
| `migasfree sync --devices`                                  | Selectively synchronizes the device subsystem.                                                  |
| `migasfree info` / `migasfree info -j`                      | Queries computer info registered on the server (in JSON with `-j`).                             |
| `migasfree attributes`                                      | Queries assigned attributes and computer CID identifier (`-j` or `--cid`).                      |
| `migasfree traits` / `migasfree traits <PREFIX>`            | Displays the characteristics (*traits*) consolidated by the server for the computer.            |
| `migasfree tags --get` / `--set <tag>`                      | Queries or assigns tags to the computer from the command line.                                  |
| `migasfree label`                                           | Displays the computer ID label on screen (helpdesk support).                                    |
| `migasfree search <pattern>`                                | Searches available packages in assigned stores.                                                 |
| `migasfree install <package>` / `migasfree purge <package>` | Installs or uninstalls packages abstracting away the local PMS. |
| `migasfree conf`                                            | Queries or modifies local configuration (`/etc/migasfree.conf`) with `--json`.                  |
| `migasfree import-mtls <file>`                              | Manually imports packaged mTLS certificates.                                                    |
| `migasfree upload -f <package> -j <project> -s <store>`     | Uploads a package to the server store from a packaging workstation.                             |

### wpt (Windows Package Tool)

On Microsoft Windows workstations, `wpt` acts as the native package manager integrated with migasfree (see Chapter 17 (Windows Environment)):

| Command                                          | Description                                                                      |
|--------------------------------------------------|----------------------------------------------------------------------------------|
| `wpt update`                                     | Downloads and verifies the signed indexes of the configured repositories.        |
| `wpt search <pattern>`                           | Searches available packages in the WPT repository catalog.                       |
| `wpt install <package>` / `wpt remove <package>` | Installs (isolating dependencies in its `venv`) or uninstalls a WPT package.     |
| `wpt upgrade`                                    | Upgrades installed packages to the latest version available in the repositories. |
| `wpt list` / `wpt info <package>`                | Lists installed packages or displays detailed metadata for a package.            |

### migasfree-swarm (CLI Reference)

`migasfree-swarm` centralizes the Docker Swarm cluster lifecycle: stack deployment, security, topology, and backup (see Chapter 9 (Infrastructure)):

| Command                                            | Description                                                                       |
|----------------------------------------------------|-----------------------------------------------------------------------------------|
| `migasfree-swarm config`                           | Generates initial cluster configuration (`cluster.conf`).                         |
| `migasfree-swarm deploy` / `undeploy` / `redeploy` | Deploys, tears down, or reinstalls a service stack (`-all` suffix for all).       |
| `migasfree-swarm pull`                             | Pulls all service images.                                                         |
| `migasfree-swarm consoles-dev` / `consoles-pro`    | Enables or disables the development consoles (Flower, pgAdmin, and RedisInsight). |
| `migasfree-swarm secret`                           | Displays console access credentials.                                              |
| `migasfree-swarm url-admin-certificate`            | Generates a one-time URL to issue the administration certificate.                 |
| `migasfree-swarm join-worker` / `leave`            | Adds a worker node to the cluster or leaves the current node.                     |
| `migasfree-swarm backup` / `restore`               | Performs or restores PostgreSQL and Redis dumps.                                  |
| `migasfree-swarm prune`                            | Removes dangling images from the node.                                            |
| `migasfree-swarm info`                             | Displays cluster and stack information.                                           |

### Packaging and Publishing Packages

Uploading packages to the server is done from an authorized packaging workstation via `migasfree upload` (or its binary `migasfree-upload`), specifying the file, project, and target store (see Chapter 7 (Packaging)):

```bash
migasfree upload -f mi-paquete_1.0_all.deb -j Proyecto-Base -s almacén
```

### Quick Diagnostics in Swarm and Pgpool-II (PCP)

Essential commands on the *Manager* node to inspect services, logs, and production database cluster status (see Chapter 20 and Chapter 22):

| Command                                                                      | Description                                                                             |
|------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|
| `docker node ls` / `docker service ls`                                       | Shows Swarm cluster nodes and the active replicas of each service.                      |
| `docker service ps --no-trunc <STACK>_<svc>`                                 | Inspects restarts, node placement, and the exact failure reason of a service.           |
| `docker service logs -f --tail 100 <STACK>_<svc>`                            | Streams the last 100 log lines of a container in real time (`core`, `proxy`, `worker`). |
| `docker exec -it <pgpool> pcp_node_info -h localhost -U migasfree -w`        | Checks the role (`primary`/`standby`) and status (`up`/`down`) of each PostgreSQL node. |
| `docker exec -it <pgpool> pcp_attach_node -h localhost -U migasfree -w <id>` | Manually reattaches a recovered PostgreSQL replica in Pgpool-II.                        |

### migasfree-agent and migasfree-play

- **migasfree-agent**: resident service that opens mTLS-based reverse WebSocket tunnels for remote access (SSH, VNC, RDP). It has no direct commands; its remote execution is restricted by design to the `migasfree` binary (see Client Settings).
- **migasfree-play**: graphical self-service application (Electron, Vue, and Quasar) configured via environment variables; it is not administered from the command line (see Chapter 16 (Client Environment)).

To look up each configuration directive behind these commands, check Server Settings and Client Settings, or review any technical concept in the Glossary.

## PMS Reference

> A craftsman who wishes to do his work well must first sharpen his tools.
> — Confucius

This annex brings together the essential commands of the different Package Management Systems supported by migasfree. They are grouped by family, distinguishing between the **frontend** (dependency resolution against repositories) and the **backend** (direct file manipulation and local database operations). To understand the theory behind both layers and their role in the change cycle, see Chapter 2 and the hands-on lab in Chapter 7.

### APT and dpkg (Debian, Ubuntu, and derivatives)

This is the classic family based on `.deb` packages. Under normal conditions you will always operate with `apt`, saving `dpkg` for quick local inspections, standalone packages outside a repository, or recovering interrupted transactions.

#### Frontend (`apt`)

```bash
# Actualizar índices de metadatos desde los repositorios
sudo apt update

# Actualizar paquetes instalados sin retirar otros ni instalar dependencias nuevas complejas
sudo apt upgrade

# Actualización completa resolviendo cambios de dependencias o transiciones de kernel
sudo apt full-upgrade

# Instalar o actualizar uno o varios paquetes
sudo apt install <paquete>

# Desinstalar un paquete conservando sus ficheros de configuración (/etc)
sudo apt remove <paquete>

# Desinstalar un paquete eliminando también su configuración global
sudo apt purge <paquete>

# Limpiar dependencias instaladas automáticamente que ya no son necesarias
sudo apt autoremove

# Buscar paquetes disponibles por nombre o descripción
apt search <patrón>

# Mostrar la ficha completa de un paquete (versión, tamaño, dependencias, origen)
apt show <paquete>

# Ver qué versión está instalada, cuál es candidata y desde qué repositorio procede
apt policy <paquete>
```

#### Backend (`dpkg`)

```bash
# Instalar un archivo .deb local (sin resolver dependencias externas)
sudo dpkg -i <archivo.deb>

# Desinstalar un paquete a bajo nivel (remove / purge)
sudo dpkg -r <paquete>
sudo dpkg -P <paquete>

# Listar todos los ficheros instalados por un paquete
dpkg -L <paquete>

# Consultar qué paquete provee una ruta o binario concreto
dpkg -S /ruta/al/fichero

# Consultar metadatos y estado de instalación de un paquete
dpkg -s <paquete>

# Listar todos los paquetes registrados en el sistema
dpkg -l

# Completar configuraciones pendientes tras un bloqueo o corte de energía
sudo dpkg --configure -a
```

### DNF and RPM (Fedora, RHEL, Rocky Linux, and AlmaLinux)

This is the family based on `.rpm` packages. `dnf` resolves dependencies against repositories and maintains a transactional history that is very useful for auditing and rollbacks, whereas `rpm` queries and operates directly on the local database.

#### Frontend (`dnf`)

```bash
# Refrescar la caché de metadatos de los repositorios
sudo dnf makecache

# Comprobar si existen actualizaciones disponibles sin aplicarlas
dnf check-update

# Aplicar todas las actualizaciones disponibles
sudo dnf upgrade

# Instalar uno o varios paquetes
sudo dnf install <paquete>

# Desinstalar un paquete junto con sus dependencias no usadas
sudo dnf remove <paquete>
sudo dnf autoremove

# Buscar paquetes disponibles o mostrar su información detallada
dnf search <patrón>
dnf info <paquete>

# Revisar el historial de transacciones y deshacer un cambio completo
dnf history
sudo dnf history undo <id>

# Volver a la versión inmediatamente anterior de un paquete
sudo dnf downgrade <paquete>
```

#### Backend (`rpm`)

```bash
# Instalar o actualizar un archivo .rpm local con barra de progreso
sudo rpm -ivh <archivo.rpm>
sudo rpm -Uvh <archivo.rpm>

# Desinstalar un paquete sin pasar por el frontend
sudo rpm -e <paquete>

# Listar los ficheros que contiene un paquete instalado
rpm -ql <paquete>

# Identificar qué paquete es propietario de un fichero del sistema
rpm -qf /ruta/al/fichero

# Consultar ficha de metadatos y descripción de un paquete instalado
rpm -qi <paquete>

# Listar todos los paquetes RPM instalados en el equipo
rpm -qa
```

### ZYpper and RPM (openSUSE and SUSE Linux Enterprise)

It shares the `rpm` *backend* described in the previous section, but uses `zypper` as its *frontend* for dependency resolution and repository management.

#### Frontend (`zypper`)

```bash
# Refrescar los índices de repositorios configurados
sudo zypper refresh

# Actualizar los paquetes instalados dentro de la versión actual
sudo zypper update

# Actualización de distribución o resolución completa de cambios de proveedor
sudo zypper dist-upgrade

# Instalar o desinstalar un paquete
sudo zypper install <paquete>
sudo zypper remove <paquete>

# Buscar paquetes y consultar información de un paquete concreto
zypper search <patrón>
zypper info <paquete>

# Listar repositorios configurados junto con su URL
zypper lr -u
```

For local per-file queries, listing installed packages, or installing standalone `.rpm` files directly, use the same `rpm` commands detailed for the Red Hat family.

### Pacman (Arch Linux and Manjaro)

Unlike APT or DNF, `pacman` packs repository synchronization (`-S` flag), local package queries (`-Q`), and direct installation of `.pkg.tar.zst` files (`-U`) into a single binary.

```bash
# Sincronizar índices y actualizar todo el sistema (en Arch no conviene usar -Sy sin u)
sudo pacman -Syu

# Instalar un paquete desde los repositorios
sudo pacman -S <paquete>

# Desinstalar un paquete junto con sus dependencias no requeridas por otros
sudo pacman -Rs <paquete>

# Buscar en repositorios y consultar ficha remota
pacman -Ss <patrón>
pacman -Si <paquete>

# Instalar un paquete local compilado (.pkg.tar.zst)
sudo pacman -U <archivo.pkg.tar.zst>

# Consultar paquetes locales: todos, ficha, ficheros incluidos o dueño de una ruta
pacman -Q
pacman -Qi <paquete>
pacman -Ql <paquete>
pacman -Qo /ruta/al/fichero
```

### APK (Alpine Linux)

`apk` is the lightweight package manager used in minimalist environments as well as in Alpine-based container and MCS images.

```bash
# Actualizar el índice de repositorios disponibles
apk update

# Actualizar todos los paquetes instalados
apk upgrade

# Instalar o retirar un paquete
apk add <paquete>
apk del <paquete>

# Buscar paquetes e inspeccionar descripción o ficheros incluidos
apk search <patrón>
apk info <paquete>
apk info -L <paquete>

# Consultar qué paquete es dueño de un fichero y listar paquetes instalados
apk info --who-owns /ruta/al/fichero
apk list --installed
```

### WPT (Microsoft Windows)

On Microsoft Windows workstations there is no unified OS-level PMS comparable to APT or RPM; migasfree integrates **WPT** (*Windows Package Tool*) to provide signed indexes, caching, and a matching workflow for updates and auditing. See Chapter 17 for architectural and packaging details.

```powershell
# Actualizar los catálogos locales desde sources.list
wpt update

# Actualizar todos los paquetes con nueva versión en los despliegues activos
wpt upgrade

# Instalar o desinstalar paquetes desde PowerShell
wpt install <paquete>
wpt remove <paquete>

# Buscar paquetes disponibles o listar los instalados
wpt search <patrón>
wpt list

# Empaquetar una receta local (wpt.yml + scripts) en formato WPT
wpt build .\<paquete>\
```

## Glossary

> The beginning of wisdom is to call things by their proper name.
> — Chinese proverb

This glossary brings together the essential technical terminology of migasfree and Software Configuration Management (SCM) used throughout the book, serving as a quick reference to unify concepts across administration, development, and operations.

Alert
: Visual notice or notification log generated by the migasfree server for the administrator to give priority attention to a relevant event, technical fault, or operational drift on one or more fleet computers.

Mapper Algorithm
: Algorithm used by the migasfree TDA module to summarize thousands of computers into a manageable visual map. Instead of showing a giant table, it groups similar machines into nodes according to the criterion or “lens” you choose (errors, age, software) and connects groups that share computers with lines so anomalies jump right out.

Store
: Centralized storage space and repository on the server hosting software packages and their control files (metadata) associated with a project, organized according to their release status.

Scope
: Subset of computers defined within a domain to limit visibility, filtering, and delegated administration scope to specific operators.

Topological Data Analysis
: See TDA.

REST API
: Application Programming Interface based on HTTP and REST principles, exposing migasfree resources and operations in JSON format for external integrations and automation.

APK
: Alpine Package Keeper. Native, lightweight, and high-performance package manager used in Alpine Linux and in the MCS cloning system.

App Paths
: Microsoft Windows registry key where the WPT manager registers the primary application executables to allow clean invocation without polluting the PATH.

APT
: Advanced Package Tool. Standard high-level package manager in Debian and Ubuntu-based GNU/Linux distributions that resolves dependencies and interacts with deb repositories.

Apt-cacher-ng
: Specialized HTTP software package caching proxy server deployed in remote branch offices to drastically reduce WAN bandwidth consumption.

Attribute
: Specific piece of data or tag (such as `NET-192.168.1.0/24` or `STR-SSD`) generated by a formula when inspecting a computer during synchronization. It is used to classify the fleet and decide which machines receive each deployment or printer.

Audit
: Systematic inspection, traceability, and continuous evaluation procedure regarding software changes, hardware status, and configurations applied across the fleet.

Auto-failover
: Automatic failover mechanism in which a replica node takes over the primary role after a failure. In migasfree v5, it is intentionally disabled in Pgpool-II to avoid *split-brain* scenarios, promoting the primary in a controlled manner via `POSTGRES_PRIMARY_NODE`.

AZLinux
: Corporate GNU/Linux distribution of the Zaragoza City Council based on Debian/Ubuntu and entirely managed with migasfree to support municipal workstations.

Backpressure
: Containment mechanism (safety brake) through which the `manager` service and Redis hold back and space out incoming synchronizations during computer avalanches or slow database responses, preventing the server from collapsing.

Transactional Backup
: Consistent backup that preserves the exact state of relational databases (PostgreSQL) and in-memory structures (Redis) at a given point in time.

Bootstrap
: Initialization and autonomous initial installation process whereby the base management tool (such as `windows-package-tool`) is deployed onto a clean system to enable it to download and configure the rest of the suite.

Brownfield
: An existing IT environment or production fleet (machines installed manually or via previous tools) that must be progressively onboarded to migasfree without wiping or disrupting legacy software and configurations, as opposed to a from-scratch (*greenfield*) deployment.

Closed-Loop Control
: Governance principle (*closed-loop governance*) according to which the actual state of client workstations is continuously and automatically inspected, reported, and remediated against the target state defined in server policies.

CA
: Certificate Authority. Internal migasfree cryptographic entity responsible for issuing, signing, and revoking X.509 certificates for machines and services.

Deployment Schedule
: Time rule establishing the start date, expiration date, and progressive rollout delay in days for the distributed application of a deployment.

Change
: Planned technical activity that modifies a Software Configuration Item (SCI), generating a new identifiable and traceable version within the change control system.

Tag Category
: Taxonomic grouping used to classify and organize administrative tags (e.g., Sites, Departments, Classrooms, or User Profiles).

CCS
: Change Control System. Set of procedures and tools responsible for tracking, governing, validating, and auditing modifications made to systems and packages over time.

Celery
: Asynchronous task queue framework based on message passing used by migasfree to delegate heavy processing and concurrent synchronization to background workers.

Machine Certificate
: X.509 cryptographic file (`cert.pem` and `key.pem`) that securely and unambiguously binds a client workstation’s identity to the server’s corporate CA.

TLS/SSL Certificate
: Digital server certificate enabling HTTPS communication encryption and authenticating the web server’s FQDN to browsers and clients.

CI/CD
: Continuous Integration / Continuous Delivery. Automation of the packaging cycle: every time you commit a change in Git, an automated process builds the package in a clean environment, validates it, and uploads it to the migasfree server.

Convergence Cycle
: Ordered sequence of steps executed by `migasfree-client` on each synchronization to leave the computer in the state specified by the server: certificate identification (mTLS), data and hardware collection, instruction download, package installation or removal via the local manager (`apt`, `dnf`, `wpt`…), printer configuration, and final result reporting.

CID
: Computer Identifier. Unique, sequential, and immutable integer assigned by the server to a computer’s motherboard upon self-registration.

Attribute Set
: Reusable group combining several attributes (with inclusion and exclusion rules) to define computer profiles—for example, “Linux laptops at the North site not belonging to IT”—allowing sets to be nested within each other while preventing infinite loops.

Package Set
: Logical and versioned grouping of one or more packages within a store, designed to be assigned as a coherent atomic unit to software deployments.

Operational Consoles
: Unified dashboard accessible at `/status` bringing together diagnostic tools, real-time metrics, and stack administration (Portainer, Flower, pgAdmin, RedisInsight).

Declarative Convergence
: Mechanism by which the migasfree client computes discrepancies between the computer’s current state and server directives, executing necessary package manager transactions to reach the target state without manual intervention.

Core
: Central migasfree server microservice (built with Django) managing the data model, business logic, web administration console, and primary REST API.

CUPS
: Common UNIX Printing System. Standard modular print system and server for UNIX and Linux managed by migasfree to automatically deploy and configure print queues.

Datashares
: Shared storage volumes (local or NFS) where packages, software repositories, machine certificates, and server public keys are stored.

dd
: Classic UNIX utility for low-level block-by-block data copying and conversion, used in the MCS cloning engine.

Configuration Drift
: Silent discrepancy that builds up over time between what you think is installed on your computers and their actual state, caused by manual SSH changes, reinstalls, or unrecorded emergency patches.

Deployment
: Declarative directive associating a set of packages from a store with a target group of computers, conditioned by attributes, singularities, or tags.

Base Deployment
: Highest-priority permanent deployment designed to establish the core, immutable operating system configuration across all linked machines.

Permanent Deployment
: Continuous deployment without an expiration date, ensuring assigned software and configurations remain active indefinitely across the fleet.

Temporary Deployment
: Deployment subject to a temporal schedule that automatically expires upon reaching its deadline, ideal for transient migration campaigns or one-off installations.

File Diverts
: Packaging mechanism (*diverts*) allowing a corporate package to override an original OS configuration file without conflicting with the upstream maintainer’s package.

Disaster Recovery
: Planned set of technical procedures and policies aimed at restoring migasfree infrastructure, data, and service operations following a major disaster.

Logical Device
: Abstract representation in migasfree of a physical peripheral (such as printers or scanners), decoupled from the specific computer it is connected to.

Jaccard Distance
: Formula for measuring how similar two computers’ packages or attributes are by looking only at what they **do** have, ignoring what both are missing. It prevents two distinct machines from looking identical simply because neither has the thousands of other packages available in the repository.

Domain
: Logical partition of the migasfree database isolating computer management and visibility according to delegated organizational or departmental scopes.

Error
: Syntax error, technical failure, or runtime exception detected during communication or package manager transactions on the client.

Deployment Rollout Delay
: Time dispersion mechanism distributing the actual rollout of a deployment over a span of days, avoiding traffic spikes and WAN saturation.

Computer Status
: Operational status assigned to a machine in the inventory (Assigned, Reserved, Unknown, In Repair, Available, or Decommissioned) governing its synchronization.

Tag
: Administrative label (*tag*) assigned manually or automatically to a computer to classify it or dynamically condition deployment application.

Manufacturer
: Administrative entity cataloging supported commercial hardware and peripheral brands.

Fault
: Anomalous condition, functional issue, or system degradation actively detected on the client after evaluating a *Fault definition* directive.

FileBrowser
: Web tool integrated into the operational consoles to visually browse, inspect, and manage files in migasfree shared storage.

Flower
: Real-time web monitoring console for Celery clusters allowing supervision of asynchronous task statuses, active workers, and execution rates.

Formula
: Executable code (Python or shell script) evaluated on the client workstation to inspect and return a specific hardware, software, or user attribute.

System Formula
: Predefined formula built into the migasfree core to introspect universal hardware and operating system properties.

User Formula
: Custom formula created by administrators to collect data or characteristics specific to the corporate or business environment.

FQDN
: Fully Qualified Domain Name. Canonical, DNS-resolvable hostname of the migasfree server, essential for mTLS certificate validation.

SCM
: Software Configuration Management (SCM). Software engineering discipline identifying, controlling, maintaining integrity, and auditing changes in computer systems throughout their lifecycle.

GitOps
: Way of working in which all configuration files, scripts, and package recipes live in a team-reviewed Git repository, and any change in production goes through that repository instead of editing machines by hand.

GPG
: GNU Privacy Guard. Encryption and digital signature tool used by migasfree to cryptographically sign package repository metadata.

HAProxy
: High-performance load balancer and reverse proxy centralizing inbound traffic, SSL/TLS termination, and routing to stack microservices.

Idempotence
: Fundamental property whereby repeated execution of a configuration operation produces exactly the same system result without cumulative side effects.

Jinja2
: Python text templating engine used by MCS to replace placeholders (such as `{{ hostname }}`) with the real data entered by the technician when cloning a computer.

JWT
: JSON Web Token. Compact open standard supported by migasfree (alongside DRF tokens) for secure user and process authentication and authorization across the REST API.

Lens (TDA)
: Criterion or point of view you choose in the TDA module to sort and group computers on the map depending on what you want to investigate (health and errors, hardware obsolescence, installed software, migrations, or synchronization times).

Release
: Formal action of promoting and placing a specific package version into a software store, making it available for distribution via deployments.

Baseline
: Formal specification (*baseline*) or agreed set of SCI versions serving as a stable, frozen starting point for subsequent development or changes.

Command Whitelist
: Security mechanism built into `migasfree-agent` that restricts remote executions exclusively to the `migasfree` binary without *shell* interpretation.

lshw
: Command-line utility for GNU/Linux generating a detailed hierarchical report on the computer’s physical components and hardware configuration.

lshw-windows-emulator
: Tool emulating the standard JSON output of `lshw` on Microsoft Windows systems, translating WMI/CIM hardware classes to enable homogeneous inventorying.

Manager
: High-performance microservice built with FastAPI responsible for reactive synchronization management, concurrency control, and remote tunnel orchestration.

MCP
: Model Context Protocol. Interoperability protocol enabling AI models and agents to interact securely with migasfree data and APIs.

MCS
: Migasfree Clone System. Lightweight deployment OS based on Alpine Linux designed for master disk image cloning over network (HTTP streaming) or USB drive.

Metadata
: Structured data describing contents, dependencies, version, compatible architectures, and control directives of a package or software item.

MGI
: Migasfree Golden Image. Standardized, reproducible, and declarative golden master system image packaged as a base artifact for unattended cloning with MCS.

migasfree-agent
: Continuous background service establishing secure, mTLS-based reverse WebSocket tunnels with the server, enabling interactive remote support (SSH, VNC, RDP, web terminal).

migasfree-client
: Workstation synchronization engine responsible for negotiating secure mTLS channels, discovering inventory, evaluating directives, and converging state via the package manager.

migasfree-play
: Desktop graphical application (Electron, Vue, and Quasar) providing a corporate self-service app store where users install approved software.

migasfree-swarm
: Command-line orchestration tool to deploy, scale, back up, and manage the migasfree microservice cluster on Docker Swarm.

Device Model
: Technical spec sheet in migasfree defining a specific peripheral along with its PPD drivers and supported configuration options.

mTLS
: Mutual Transport Layer Security (*Mutual TLS*). Cryptographic protocol where both client and server authenticate each other using X.509 certificates.

Tunnel Multiplexing
: Technique used by `migasfree-agent` to carry multiple independent communication channels (control channels, SSH terminals, VNC or RDP sessions) over a single persistent WebSocket connection.

NFS
: Network File System. Distributed file system protocol used in multi-node deployments to share data volumes among all swarm cluster nodes.

Deployment Level
: Package assignment mode in a deployment determining whether installation is mandatory (Admin Level) or on-demand (User Level in migasfree-play).

NSSM
: Non-Sucking Service Manager. Windows service wrapper used to run `migasfree-agent` as a native, resilient operating system service.

Observability
: Ability to monitor in real time both the health of the migasfree server (containers, databases, and queues at `/status`) and the health of the computer fleet (synchronizations, errors, and faults).

OpenAPI
: Standard, interactive specification for documenting and describing RESTful APIs (Swagger), accessible at `/docs/` and from `/status` by clicking **core**.

Overlay
: Customization and script layer merged on top of the base system during MCS ISO image creation.

Package
: Standardized archive file (such as .deb, .rpm, .apk, or .wpt) encapsulating files, control scripts, and metadata ready for package manager processing.

Configuration Package
: Software package (*config package*) specifically intended not to compile binaries, but to apply and version configuration directives, themes, or file diverts.

Orphan Package
: Package hosted in a server store that is not linked to any active deployment.

EFI Partition
: FAT32-formatted disk partition containing bootloader binaries for motherboards with UEFI architecture.

HOME Partition
: Dedicated disk partition (`HOME.raw`) storing users’ personal data and configurations decoupled from the operating system.

SYSTEM Partition
: Primary disk partition (`SYSTEM.raw`) hosting the OS root filesystem and applications in the MCS image structure.

User Profile
: Set of permissions and role restrictions assigned to a user account within the migasfree web management console.

pgAdmin
: Web-based graphical administration and analytics environment for PostgreSQL database servers, integrated into development operational consoles.

Pgpool-II
: Middleware for PostgreSQL that acts as a read query load balancer, connection pooler, automatic replica reattachment manager (*auto-attach*), and declarative primary failover manager.

Platform
: Definition of client operating system distribution and architecture (Debian, Ubuntu, Red Hat, Alpine, Windows) managed by a project.

PMS
: Package Management System. Native OS program (APT, DNF, Pacman, APK, WPT) responsible for resolving dependencies and installing software.

Portainer
: Container management web UI integrated into migasfree operational consoles to monitor resources and inspect live logs.

PostgreSQL
: Advanced transactional relational database management system used by migasfree as its primary structured data storage engine.

PPD
: PostScript Printer Description. Text file describing the capabilities, fonts, and advanced configuration options of a CUPS printer driver.

Deployment Priority
: Numerical conflict-resolution criterion determining which deployment takes precedence when conflicting directives exist for the same package on a given computer.

Project
: Primary organizational entity in migasfree defining the base OS, package stores, encryption keys, and directives for a fleet of workstations.

Packaging Workstation
: Authorized workstation equipped with certificates and signing keys to upload packages to the server via the `migasfree upload` command.

Python-Shell
: Node.js bridge module used in `migasfree-play` to safely run Python calls and commands from the Electron backend.

QEMU
: Hardware machine emulator and virtualizer used to test and validate golden master images and MCS cloning processes in dev environments.

RBAC
: Role-Based Access Control. Profile-based permission system (such as `Reader`, `Packager`, `Domain Admin`, or `Configurator`) so that each technician can only perform the tasks corresponding to their role.

RDP
: Remote Desktop Protocol. Microsoft remote desktop protocol natively supported through secure `migasfree-agent` tunnels on Windows workstations.

Redis
: In-memory data structure store used in the stack as a transactional caching datastore and messaging queue for Celery workers.

RedisInsight
: Interactive visual console for inspecting, memory analysis, and monitoring keys and queues in Redis.

Device Replacement
: Administrative action replacing a faulty physical device with a new one, automatically inheriting its previous assignment and settings.

Computer Replacement
: Procedure whereby a new machine inherits the CID, attributes, history, and deployments of a replaced computer.

Rolling Update
: Zero-downtime rolling update strategy where service replicas are replaced progressively without interrupting platform availability.

RPM
: RPM Package Manager. Standard package format and management system across the Red Hat distribution family (RHEL, Fedora, Rocky Linux).

RPO
: Recovery Point Objective. Metric of the maximum tolerable amount of data loss expressed in elapsed time since the last backup.

RTO
: Recovery Time Objective. Maximum allowable duration to restore full service operations following an outage.

SCI
: Software Configuration Item. Software entity (source code, configuration file, binary, or documentation) subject to SCM control, versioning, and tracking disciplines.

Singularity
: Combined logical expression or boolean formula enabling surgical segmentation and identification of computer groups.

SMS
: Systems Management System. Comprehensive solution for managing, inventorying, configuring, and delivering software across computer fleets.

SRE
: Site Reliability Engineering. Discipline focused on keeping production services stable, monitored, and highly available.

SSE
: Server-Sent Events. A unidirectional HTTP channel used both in the `/status` dashboard to receive live charts and data without reloading the browser and by `mcp-server` to connect AI assistants.

Swarm
: Docker’s native clustering orchestration mode used by migasfree to coordinate high availability, load balancing, and microservice isolation.

Systemd Timer
: Native system timer used in Linux to schedule automatic `migasfree-client` synchronizations with randomized dispersion (*RandomizedDelaySec*).

TDA
: Topological Data Analysis. Visual migasfree tool that summarizes thousands of computers into an interactive 3D map using the Mapper algorithm, grouping similar machines to spot recurring faults, obsolete hardware, or unmanaged software at a glance.

Telemetry
: Set of performance metrics, usage statistics, status logs, and historical data gathered from each client during each sync session.

Trait
: Final characteristic or attribute consolidated by the server for a specific computer after synchronization; whenever one changes compared to the previous sync, `migasfree-client` triggers the scripts in `events.d/`.

Triad
: Coordinated suite of the three migasfree client components (`migasfree-client`, `migasfree-agent`, and `migasfree-play`), covering configuration convergence, secure remote access, and the user self-service catalog, respectively.

Reverse Tunnel
: Secure communication channel initiated from the client towards port 443 of the server, allowing administrators remote access to the computer without opening local inbound ports.

Turbo Clone
: High-speed cloning technique in MCS based on direct network streaming of raw disk images through pipeline streams (`wget | dd`).

UUID
: Universally Unique Identifier. 128-bit alphanumeric string used to unambiguously identify a client machine’s motherboard.

Virtualenv
: Isolated Python virtual environment (`venv`) encapsulating dependencies and interpreters independently of the host operating system.

Vitalinux
: Educational operating system of the Autonomous Community of Aragon based on Ubuntu and centrally governed via migasfree to support educational centers.

Wheel
: Standard binary packaging format for Python libraries (`.whl`), used by WPT to deploy dependencies in isolated virtual environments without compiling on the client machine.

WMI
: Windows Management Instrumentation. Microsoft Windows COM-based management and instrumentation infrastructure allowing inspection of hardware, devices, and OS state, used by `lshw-windows-emulator`.

WPT
: Windows Package Tool. Modular package manager for Microsoft Windows implementing isolated Python virtual environments (`venv`) and `App Paths` registry entries.
