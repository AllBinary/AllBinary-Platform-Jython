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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.globals.UrlGlobalsInterface import UrlGlobalsInterface


#implements
@java_inherited_overloads
class AppUrlGlobals(UrlGlobalsInterface):
    NULL_APP_URL_GLOBALS = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("lockObject", None)
        vars(self).setdefault("path", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.thread.SynchObject import SynchObject
        self.lockObject = SynchObject()
        self.path = StringUtil.getInstance().EMPTY_STRING

    def __init__(self):
        AppUrlGlobals._java_defaults(self)
        super(AppUrlGlobals, self).__init__()
        AppUrlGlobals._init_fields(self)
    

    def isTestingMode(self):
        return False
    

    def getWebappPath(self):
        return self.path
    

    @java_hints(path="str")
    def setWebappPath(self, path):
        with java_monitor(self.lockObject):
            self.path = path
            if not (self.path.endswith("\\") or self.path.endswith("/")):
                self.path = (self.path if self.path is not None else "null") + "\\"
    

    def getTestHtmlPath(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
    

    # throws Exception
    def getMainPath(self):
        return self.path
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.thread.SynchObject import SynchObject


def _AppUrlGlobals_NULL_APP_URL_GLOBALS():
    return AppUrlGlobals()

lazy_static(AppUrlGlobals, "NULL_APP_URL_GLOBALS", _AppUrlGlobals_NULL_APP_URL_GLOBALS)

