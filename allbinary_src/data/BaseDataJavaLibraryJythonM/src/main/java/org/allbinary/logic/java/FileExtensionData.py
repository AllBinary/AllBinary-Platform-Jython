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
# package org.allbinary.logic.java

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class FileExtensionData(object):
    instance = None

    def _init_fields(self):
        self.DOT_JAVA_SOURCE = ".java"
        self.JAVA_SOURCE = "java"
    

    @staticmethod
    def getInstance():
        return FileExtensionData.instance
    

    def __init__(self):
        FileExtensionData._init_fields(self)


def _FileExtensionData_instance():
    return FileExtensionData()

lazy_static(FileExtensionData, "instance", _FileExtensionData_instance)

