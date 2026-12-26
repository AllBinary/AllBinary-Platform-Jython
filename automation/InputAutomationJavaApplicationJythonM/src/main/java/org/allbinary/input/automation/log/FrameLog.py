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
# package org.allbinary.input.automation.log

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class FrameLog(object):
    frameBytes = None
    info = None
    actions = None

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        if "frame" not in vars(self): self.frame = None
        self.infoStringBuffer = StringMaker()
        self.actionsStringBuffer = StringMaker()
    

    @java_hints(frame="int")
    def __init__(self, frame):
        FrameLog._init_fields(self)
        self.frame = frame
    

    @java_hints(infoString="str")
    def addInfo(self, infoString):
        self.infoStringBuffer.append(infoString)
    

    @java_hints(vectorOfStrings="BasicArrayList")
    def addActions(self, vectorOfStrings):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        size = vectorOfStrings.size()
        for index in range(0, size):
            self.addAction(vectorOfStrings.get(index))
    

    @java_hints(action="str")
    def addAction(self, action):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.actionsStringBuffer.append(action)
        self.actionsStringBuffer.append(CommonSeps.getInstance().NEW_LINE)
    

    # throws Exception
    def write(self):
        from ab.java.io.File import File
        from ab.java.io.FileOutputStream import FileOutputStream
        from ab.org.allbinary.input.automation.ImageOutputData import ImageOutputData
        from ab.org.allbinary.logic.java.number.LongUtil import LongUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        filePathStringBuffer = StringMaker()
        filePathStringBuffer.append(ImageOutputData.SAVE_PATH)
        filePathStringBuffer.append(LongUtil.fillIn(unicode(self.frame)))
        filePathStringBuffer.append(".txt")
        filePath = unicode(filePathStringBuffer)
        fileOutputStream = FileOutputStream(File(filePath))
        fileOutputStream.write(FrameLog.frameBytes)
        fileOutputStream.write(java_get_bytes(unicode(self.getFrame())))
        fileOutputStream.write('\n')
        fileOutputStream.write(FrameLog.info)
        fileOutputStream.write(java_get_bytes(unicode(self.infoStringBuffer)))
        fileOutputStream.write('\n')
        fileOutputStream.write(FrameLog.actions)
        fileOutputStream.write(java_get_bytes(unicode(self.actionsStringBuffer)))
        fileOutputStream.close()
    

    def getFrame(self):
        return self.frame
# from java.io.File import File
# from java.io.FileOutputStream import FileOutputStream
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.input.automation.ImageOutputData import ImageOutputData
# from org.allbinary.logic.java.number.LongUtil import LongUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


def _FrameLog_frameBytes():
    return java_get_bytes(unicode("Frame: "))

lazy_static(FrameLog, "frameBytes", _FrameLog_frameBytes)

def _FrameLog_info():
    return java_get_bytes(unicode("Info: \n"))

lazy_static(FrameLog, "info", _FrameLog_info)

def _FrameLog_actions():
    return java_get_bytes(unicode("Actions: \n"))

lazy_static(FrameLog, "actions", _FrameLog_actions)

