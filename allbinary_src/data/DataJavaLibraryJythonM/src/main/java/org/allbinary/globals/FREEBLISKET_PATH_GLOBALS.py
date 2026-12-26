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
# package org.allbinary.globals

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class FREEBLISKET_PATH_GLOBALS(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        if "INSTALLPATH" not in vars(self): self.INSTALLPATH = None
        if "XSLPATH" not in vars(self): self.XSLPATH = None
        self.TEMPLATEPATH = "template" + java_str(AbPathData.getInstance().SEPARATOR)
        self.STYLEPATH = (self.TEMPLATEPATH if self.TEMPLATEPATH is not None else "null") + "style" + java_str(AbPathData.getInstance().SEPARATOR)
        self.THEMEPATH = (self.STYLEPATH if self.STYLEPATH is not None else "null") + "theme" + java_str(AbPathData.getInstance().SEPARATOR)
        self.DBINITPATH = java_str(PATH_GLOBALS.getInstance().INIT_PATH) + "db" + java_str(AbPathData.getInstance().SEPARATOR)
        self.LINEDATAPATH = java_str(PATH_GLOBALS.getInstance().INIT_PATH) + "lineData" + java_str(AbPathData.getInstance().SEPARATOR)
        if "CONFIGURATIONPATH" not in vars(self): self.CONFIGURATIONPATH = None
        if "USERCONFIGURATIONPATH" not in vars(self): self.USERCONFIGURATIONPATH = None
        if "CONTEXTCONFIGURATIONPATH" not in vars(self): self.CONTEXTCONFIGURATIONPATH = None
        self.LICENSEERRORPAGE = "LicensingError.jsp"
        self.ERRORPAGE = "Error.jsp"
    

    @staticmethod
    def getInstance():
        return FREEBLISKET_PATH_GLOBALS.instance
    

    def __init__(self):
        from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        FREEBLISKET_PATH_GLOBALS._init_fields(self)
        stringBuffer = StringMaker()
        stringBuffer.append("install")
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        self.INSTALLPATH = unicode(stringBuffer)
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(PATH_GLOBALS.getInstance().INIT_PATH)
        stringBuffer.append("views")
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        self.XSLPATH = unicode(stringBuffer)
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(self.XSLPATH)
        stringBuffer.append("configuration")
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        self.CONFIGURATIONPATH = unicode(stringBuffer)
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(self.CONFIGURATIONPATH)
        stringBuffer.append("user")
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        self.USERCONFIGURATIONPATH = unicode(stringBuffer)
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(self.CONFIGURATIONPATH)
        stringBuffer.append("context")
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        self.CONTEXTCONFIGURATIONPATH = unicode(stringBuffer)
        stringBuffer.delete(0, stringBuffer.length())
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker
from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS


def _FREEBLISKET_PATH_GLOBALS_instance():
    return FREEBLISKET_PATH_GLOBALS()

lazy_static(FREEBLISKET_PATH_GLOBALS, "instance", _FREEBLISKET_PATH_GLOBALS_instance)

