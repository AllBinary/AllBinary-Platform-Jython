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
# package org.allbinary.logic.io

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class BufferedLineReader(object):

    def _init_fields(self):
        if "tmpIn" not in vars(self): self.tmpIn = None
    

    @java_hints(file="AbFile")
    def __init__(self, file):
        from ab.java.io.BufferedReader import BufferedReader
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil
        BufferedLineReader._init_fields(self)
        self.tmpIn = BufferedReader(FileReader(AbFileNativeUtil.get(file)))
    

    @java_hints(readAheadIndex="long")
    def readUpToLines(self, readAheadIndex):
        pass
    

    # throws Exception
    def readLine(self):
        return self.tmpIn.readLine()
    

    # throws Exception
    def ready(self):
        return self.tmpIn.ready()
    

    def getSize(self):
        return 0
    

    def getCurrent(self):
        return 0
# from java.io.BufferedReader import BufferedReader
# from java.io.FileReader import FileReader
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil


