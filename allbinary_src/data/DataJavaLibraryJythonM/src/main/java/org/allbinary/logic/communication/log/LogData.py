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
# package org.allbinary.logic.communication.log

from __future__ import absolute_import, division, print_function, unicode_literals



class LogData(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        self.MAX = 5000000
        self.extension = "log"
        self.backupFileExt = unicode(AbPathData.getInstance().EXTENSION_SEP) + "bak" + unicode(AbPathData.getInstance().EXTENSION_SEP) + "txt"
        self.ALLBINARY = "allbinary"
        self.NAME = "LOG_NAME"
        self.DESCRIPTION = "LOG_DESCRIPTION"

    def __init__(self):
        LogData._init_fields(self)
# from org.allbinary.logic.io.path.AbPathData import AbPathData


