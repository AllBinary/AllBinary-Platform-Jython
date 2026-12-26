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
# package org.allbinary.business.init

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InitInfo2(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.io.file.directory.Directory import Directory
        self.directory = Directory.getInstance()

    def __init__(self):
        InitInfo2._init_fields(self)
    

    @staticmethod
    def getInstance():
        return InitInfo2.instance
    

    @java_hints(value="AbPath")
    def isTestHtmlPathValid(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return (getattr(self.directory, "create_j1_1", self.directory.create) if type(self.directory).__name__ == "Directory" else self.directory.create)(value)
    

    @java_hints(value="AbPath")
    def isMainPathValid(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return (getattr(self.directory, "create_j1_1", self.directory.create) if type(self.directory).__name__ == "Directory" else self.directory.create)(value)
# from org.allbinary.logic.io.file.directory.Directory import Directory
# from org.allbinary.logic.io.path.AbPath import AbPath


def _InitInfo2_instance():
    return InitInfo2()

lazy_static(InitInfo2, "instance", _InitInfo2_instance)

