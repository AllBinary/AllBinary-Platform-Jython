# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.input.automation

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.System import System
import os
import platform
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageOutputData(object):
    SAVE_PATH = None
    

    def __init__(self):
        pass
# from org.allbinary.logic.io.file.FilePathData import FilePathData
# from org.allbinary.logic.string.StringMaker import StringMaker


def _ImageOutputData_SAVE_PATH():
    from ab.org.allbinary.logic.io.file.FilePathData import FilePathData
    from ab.org.allbinary.logic.string.StringMaker import StringMaker
    return unicode(StringMaker().append(System.getProperty("user.dir")).appendchar(FilePathData.getInstance().SEPARATORCHAR).append("saves").appendchar(FilePathData.getInstance().SEPARATORCHAR))

lazy_static(ImageOutputData, "SAVE_PATH", _ImageOutputData_SAVE_PATH)

