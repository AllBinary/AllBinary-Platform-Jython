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
# package org.allbinary.logic.communication.log.config.type

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LogConfigTypeFactory(object):
    instance = None

    def _init_fields(self):
        self.NO_DESCRIPTION = "No Description"
        self.OS = LogConfigType("Operating System", self.NO_DESCRIPTION)
        self.FACTORYERROR = LogConfigType("Factory Error", self.NO_DESCRIPTION)
        self.FILE = LogConfigType("File", self.NO_DESCRIPTION)
        self.FILEERROR = LogConfigType("File Error", self.NO_DESCRIPTION)
        self.IDLOGGING = LogConfigType("ID Logging", self.NO_DESCRIPTION)
        self.REPLACE = LogConfigType("Replace", self.NO_DESCRIPTION)
        self.REPLACE_INFO = LogConfigType("Replace Info", self.NO_DESCRIPTION)
        self.REPLACEERROR = LogConfigType("Replace Error", self.NO_DESCRIPTION)
    

    @staticmethod
    def getInstance():
        return LogConfigTypeFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        LogConfigTypeFactory._init_fields(self)
        LogConfigTypes.LOGGING.add(self.OS)
        LogConfigTypes.LOGGING.add(self.FACTORYERROR)
from ab.org.allbinary.logic.communication.log.config.type.LogConfigType import LogConfigType


def _LogConfigTypeFactory_instance():
    return LogConfigTypeFactory()

lazy_static(LogConfigTypeFactory, "instance", _LogConfigTypeFactory_instance)

