[Home](https://peter88213.github.io/novelibre-en/) > nv_offline_help_en plugin

---

The [novelibre](https://peter88213.github.io/novelibre-en/) Python program helps authors organize novels.  

*nv_offline_help_en* is a plugin providing offline help pages, replacing the built-in online help. 

The setup script copies the HTML help pages to the novelibre installation directory. 
The plugin automatically redirects help requests to the locally installed help pages. 

> **Warning**
>
> There's no guarantee that this plugin will always provide the most up-to-date help pages.
> So only install it if you absolutely need a help feature while you don't have Internet access. 


## Requirements

- [novelibre](https://peter88213.github.io/novelibre-en/) version $ApiVersion+

## Download and install

### Default: Executable Python zip archive

Download the latest release [nv_offline_help_en_v$Version.pyz](https://github.com/peter88213/nv_offline_help_en/raw/main/dist/nv_offline_help_en_v$Version.pyz) ($PyzSize)

- Launch *nv_offline_help_en_v$Version.pyz* by double-clicking (Windows desktop),
- or execute `python nv_offline_help_en_v$Version.pyz` (Windows), resp. `python3 nv_offline_help_en_v$Version.pyz` (Linux) on the command line.

> **Important**
>
> Many web browsers recognize the download as an executable file and offer to open it immediately. 
> This starts the installation under Windows.
> 
> However, depending on your security settings, your browser may 
> initially  refuse  to download the executable file. 
> In this case, your confirmation or an additional action is required. 
> If this is not possible, you have the option of downloading 
> the zip file. 


### Alternative: Zip file

The package is also available in zip format: [nv_offline_help_en_v$Version.zip](https://github.com/peter88213/nv_offline_help_en/raw/main/dist/nv_offline_help_en_v$Version.zip) ($ZipSize)

- Extract the *nv_offline_help_en_v$Version* folder from the downloaded zipfile "nv_offline_help_en_v$Version.zip".
- Move into this new folder and launch *setup.py* by double-clicking (Windows/Linux desktop), 
- or execute `python setup.py` (Windows), resp. `python3 setup.py` (Linux) on the command line.

---

[Changelog](docs/changelog.md)

## Usage

See the [online manual](docs/usage.md)

---

## License

This is Open Source software, and the *nv_offline_help_en* plugin is licensed under GPLv3. See the
[GNU General Public License website](https://www.gnu.org/licenses/gpl-3.0.en.html) for more
details, or consult the [LICENSE](https://github.com/peter88213/nv_offline_help_en?tab=GPL-3.0-1-ov-file) file.
