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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import os
from ab.java.lang.JavaRuntimeStatic import lazy_static


class FilePathData(object):
    instance = None

    def _init_fields(self):
        from ab.java.io.File import File
        self.SEPARATORCHAR = os.sep
        self.PATH_START = os.sep
    

    @staticmethod
    def getInstance():
        return FilePathData.instance
    

    def __init__(self):
        from ab.java.io.File import File
        FilePathData._init_fields(self)
        if os.sep == '\\':
            self.PATH_START = os.sep + os.sep
# from java.io.File import File


def _FilePathData_instance():
    return FilePathData()

lazy_static(FilePathData, "instance", _FilePathData_instance)

