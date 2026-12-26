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
# package admin.taghelpers

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class CustomLoaderHelper(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()

    def __init__(self, *args):
        if len(args) == 2:
            CustomLoaderHelper._constructor2(self, *args)
        elif len(args) == 0:
            CustomLoaderHelper._constructor0(self, *args)
    

    @java_hints(hashMap="HashMap", pageContext="PageContext")
    def _constructor2(self, hashMap, pageContext):
        from ab.java.util.HashMap import HashMap
        CustomLoaderHelper._init_fields(self)
    

    def _constructor0(self):
        CustomLoaderHelper._init_fields(self)
    

    # throws Exception
    def getWebappPath(self):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        try:
            return URLGLOBALS.getWebappPath()
        except Exception as e:
            return None
    

    # throws Exception
    @java_hints(path="str")
    def setWebappPath(self, path):
        from ab.org.allbinary.globals.AppUrlGlobals import AppUrlGlobals
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            urlGlobals = AppUrlGlobals()
            urlGlobals.setWebappPath(path)
            URLGLOBALS.init(urlGlobals)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "setWebappPath()", e)
# from java.util.HashMap import HashMap
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.globals.AppUrlGlobals import AppUrlGlobals
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


