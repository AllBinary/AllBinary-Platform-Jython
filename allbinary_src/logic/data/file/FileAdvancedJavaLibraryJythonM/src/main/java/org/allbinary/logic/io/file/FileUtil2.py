# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.logic.io.file

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class FileUtil2(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.streamUtil = StreamUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return FileUtil2.instance
    

    def __init__(self):
        FileUtil2._init_fields(self)
    

    def loadFileAsList(self, file, max, byteArray1):
        from ab.org.allbinary.logic.io.file.SimpleFileUtil import SimpleFileUtil
        from ab.org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        inputStream = None
        try:
            inputStream = AbFileInputStream.createFromAbFile(file)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.ADD, e)
        return SimpleFileUtil.getInstance().loadFileAsList(inputStream, max, byteArray1)
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _FileUtil2_instance():
    return FileUtil2()

lazy_static(FileUtil2, "instance", _FileUtil2_instance)

