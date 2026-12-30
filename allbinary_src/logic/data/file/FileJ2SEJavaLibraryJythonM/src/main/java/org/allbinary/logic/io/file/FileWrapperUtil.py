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
# package org.allbinary.logic.io.file

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class FileWrapperUtil(object):
    

    @staticmethod
    @java_hints(files="list[object]")
    def wrapFiles(files):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.java.io.File import File
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        try:
            abFileArray = [None] * (len(files))
            for index in range((_jw if [_jw for _jw in (len(files) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
                abFileArray[index] = AbFile(files[index])
            return abFileArray
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.putSE("Exception Wrapping Files", "FileWrapperUtil", "wrapFiles", e)
            return [None] * (0)
    

    @staticmethod
    @java_hints(file="File")
    def wrapFile(file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.java.io.File import File
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        try:
            return AbFile(file)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.putSE("Exception Wrapping File", "FileWrapperUtil", "wrapFile", e)
            return AbFile.NULL_FILE
# from java.io.File import File
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil


