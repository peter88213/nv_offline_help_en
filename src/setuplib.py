"""nv_offline_help_en installer library module. 

Version @release

Copyright (c) 2024-2026 Peter Triesberger
For further information see https://github.com/peter88213/nv_offline_help_en
License: GNU GPLv3 (https://www.gnu.org/licenses/gpl-3.0.en.html)
"""
import glob
import os
from pathlib import Path
from shutil import copy2
from shutil import copytree
from shutil import rmtree
import sys
import zipfile

PLUGIN = 'nv_offline_help_en.py'
VERSION = '@release'

pyz = os.path.dirname(__file__)


def extract_file(sourceFile, targetDir):
    with zipfile.ZipFile(pyz) as z:
        z.extract(sourceFile, targetDir)


def extract_tree(sourceDir, targetDir):
    with zipfile.ZipFile(pyz) as z:
        for file in z.namelist():
            if file.startswith(f'{sourceDir}/'):
                z.extract(file, targetDir)


def cp_tree(sourceDir, targetDir):
    copytree(sourceDir, f'{targetDir}/{sourceDir}', dirs_exist_ok=True)


def clean_up_target_directory(pluginDir, helpDir):
    rmtree(helpDir, ignore_errors=True)
    filesToDelete = glob.glob(f'{pluginDir}/nv_offline_help_*.py')
    for file in filesToDelete:
        try:
            os.remove(file)
            print(f'"{os.path.normpath(file)}" removed.')
        except:
            pass


def install(zipped):
    if zipped:
        copy_file = extract_file
        copy_tree = extract_tree
    else:
        copy_file = copy2
        copy_tree = cp_tree

    scriptPath = os.path.abspath(sys.argv[0])
    scriptDir = os.path.dirname(scriptPath)
    os.chdir(scriptDir)

    print(f'*** Installing {PLUGIN} {VERSION} ***\n')
    homePath = str(Path.home()).replace('\\', '/')
    applicationDir = f'{homePath}/.novx'
    if os.path.isdir(applicationDir):
        pluginDir = f'{applicationDir}/plugin'
        os.makedirs(pluginDir, exist_ok=True)

        # Clean up the target directory
        rmtree(f'{applicationDir}/help', ignore_errors=True)
        filesToDelete = glob.glob(f'{pluginDir}/nv_offline_help_*.py')
        for file in filesToDelete:
            try:
                os.remove(file)
                print(f'"{os.path.normpath(file)}" removed.')
            except:
                pass

        # Install the plugin.
        print(f'Copying "{PLUGIN}" ...')
        copy_file(PLUGIN, pluginDir)

        # Install the HTML help page files.
        print('Copying help pages ...')
        copy_tree('help', applicationDir)

        # Show a success message.
        print(
            f'\nSucessfully installed {PLUGIN} '
            f'at "{os.path.normpath(pluginDir)}".'
        )
    else:
        print(
            'ERROR: Cannot find a novelibre installation '
            f'at "{os.path.normpath(applicationDir)}".'
        )

    input('Press ENTER to quit.')


def main(zipped=True):
    try:
        install(zipped)
    except Exception as ex:
        print(str(ex))
        input('Press ENTER to quit.')

