# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static


class FileUnamedUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.commonSeps = CommonSeps.getInstance()

    def __init__(self):
        FileUnamedUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return FileUnamedUtil.instance
    

    @java_hints(string="str")
    def process(self, string):
        simplifiedString = string.lower()
        simplifiedString = simplifiedString.replace(self.commonSeps.SPACE, self.commonSeps.UNDERSCORE)
        simplifiedString = simplifiedString.replace(self.commonSeps.DASH, self.commonSeps.UNDERSCORE)
        return simplifiedString
# from org.allbinary.string.CommonSeps import CommonSeps


def _FileUnamedUtil_instance():
    return FileUnamedUtil()

lazy_static(FileUnamedUtil, "instance", _FileUnamedUtil_instance)

