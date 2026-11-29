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
# package org.allbinary.logic.io.path

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AbPathData(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.EXTENSION_SEP = CommonSeps.getInstance().PERIOD
        self.SEPARATORCHAR = '/'
        self.SEPARATOR = CommonSeps.getInstance().FORWARD_SLASH
    

    @staticmethod
    def getInstance():
        return AbPathData.instance
    

    def __init__(self):
        AbPathData._init_fields(self)
# from org.allbinary.logic.io.file.FilePathData import FilePathData
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps


def _AbPathData_instance():
    return AbPathData()

lazy_static(AbPathData, "instance", _AbPathData_instance)

