# Celeryfox plugins: downloads

Windows (x64) VST3 audio plugins by Celeryfox. Every release of every plugin is published here.
The plugins' source code is not public; this repository only holds the downloads.

## Download

Open [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases) and pick the newest
release of the plugin you want, or use the links below. Under **Assets**, each release has a
`...-Windows-Setup.exe` installer (recommended) and a `...-Windows-VST3.zip` for installing by hand.

| Plugin | What it is | Latest download | Buy a license |
|---|---|---|---|
| AdaptDS | Adaptive de-esser | [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases?q=AdaptDS&expanded=true) | [Gumroad](https://celeryfox.gumroad.com/l/adaptds) |
| BandCOMP | 3-band multiband compressor | [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases?q=BandCOMP&expanded=true) | [Gumroad](https://celeryfox.gumroad.com/l/bandcomp) |
| CFEQ | Clean 24-band parametric EQ with dynamic EQ, M/S, linear phase and Match EQ | [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases?q=CFEQ&expanded=true) | [Gumroad](https://celeryfox.gumroad.com/l/cfeq) |
| CleanGATE | Noise gate | [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases?q=CleanGATE&expanded=true) | [Gumroad](https://celeryfox.gumroad.com/l/cleangate) |
| FreqSPACE | Sidechain spectral ducking that makes room for a lead track | [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases?q=FreqSPACE&expanded=true) | [Gumroad](https://celeryfox.gumroad.com/l/freqspace) |
| FULLness EQ | Equalizer | [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases?q=FULLnessEQ&expanded=true) | [Gumroad](https://celeryfox.gumroad.com/l/fullnesseq) |
| LushSPACE | Delay and reverb in one: two sides, parallel or serial, with FreqSPACE unmasking | [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases?q=LushSPACE&expanded=true) | [Gumroad](https://celeryfox.gumroad.com/l/lushspace) |
| MatchPHASE | Phase alignment against a sidechain | [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases?q=MatchPHASE&expanded=true) | [Gumroad](https://celeryfox.gumroad.com/l/matchphase) |
| MultiCOMP | Compressor with classic hardware-style types | [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases?q=MultiCOMP&expanded=true) | [Gumroad](https://celeryfox.gumroad.com/l/multicomp) |
| MultiSTRIP | Channel strip rack, plus every module as its own plugin | [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases?q=MultiSTRIP&expanded=true) | [Gumroad](https://celeryfox.gumroad.com/l/multistrip) |
| SmoothCLIP | Hard / soft clipper | [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases?q=SmoothCLIP&expanded=true) | [Gumroad](https://celeryfox.gumroad.com/l/smoothclip) |
| TapeFOX | Tape machine: three switchable recorders with saturation, tape speeds, wow and flutter | [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases?q=TapeFOX&expanded=true) | [Gumroad](https://celeryfox.gumroad.com/l/tapefox) |
| ToneFOX | Guitar and bass amp suite: amps, pedals, cabs (or your own IR) and effects in one plugin | [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases?q=ToneFOX&expanded=true) | [Gumroad](https://celeryfox.gumroad.com/l/tonefox) |
| TransLIMIT | Mastering limiter | [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases?q=TransLIMIT&expanded=true) | [Gumroad](https://celeryfox.gumroad.com/l/translimit) |
| Vintage EQ Suite | Nine hardware-style vintage EQs, each its own plugin: PassiveTUBE, CurveFOX, XformEQ, SwissEQ, JapaneseEQ, ScarletFOX, BodyEQ, MassterEQ and ColossusEQ. One installer, one license key | [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases?q=VintageEQSuite&expanded=true) | [Gumroad](https://celeryfox.gumroad.com/l/vintageeqsuite) |
| VocalLINK | Linked vocal mixing: the busses make room for the lead vocal by themselves | [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases?q=VocalLINK&expanded=true) | [Gumroad](https://celeryfox.gumroad.com/l/vocallink) |
| VocalSTRIP | Vocal channel strip | [Releases](https://github.com/jasherpowers-boop/celeryfox-releases/releases?q=VocalSTRIP&expanded=true) | [Gumroad](https://celeryfox.gumroad.com/l/vocalstrip) |

## Install

1. Download `<Plugin>-vX.Y.Z-Windows-Setup.exe` and run it. It's signed by Celeryfox, and Windows asks for
   permission because plugins are installed for every user of the PC.
2. Click through the steps. The installer puts the plugin in `C:\Program Files\Common Files\VST3`
   (for MultiSTRIP, the rack and all 30 module plugins), adds the user manual to **Start > Celeryfox**,
   and adds an uninstaller.
3. Rescan plugins in your DAW.

To update, run the newer installer. To uninstall, use **Settings > Apps > Installed apps > <Plugin> (Celeryfox)**.
Your presets (in `Documents\Celeryfox`), license and saved sessions are kept.

**Without the installer:** download the zip, unzip it and copy the `.vst3` bundle (for MultiSTRIP, also the
`MultiSTRIP Modules` folder) to `C:\Program Files\Common Files\VST3`. Then rescan plugins in your DAW.

Every plugin runs fully featured for 20 days. To keep using it, buy a license on Gumroad and enter the
key from your receipt: click the fox logo at the top left of the plugin, then **Activate**.

## Updates

Click the fox logo, then **Check for updates**. The plugin looks here for a newer version.
