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
# package org.allbinary.logic.system.os

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OperatingSystemFactory(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.genericOperatingSystem = NoOperatingSystem.NO_OPERATING_SYSTEM
    

    @staticmethod
    def getInstance():
        return OperatingSystemFactory.instance
    

    def __init__(self):
        OperatingSystemFactory._init_fields(self)
    

    def getOperatingSystemInstance(self):
        with self._lock:
            return OperatingSystemFactory.__dict__["_getOperatingSystemInstance_unlocked"].__get__(self, OperatingSystemFactory)()

    def _getOperatingSystemInstance_unlocked(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        try:
            osString = unicode(StringMaker().append("OperatingSystem Info: ").append(unicode(self.genericOperatingSystem)))
            print((osString if osString is not None else "null"))
            self.logUtil.putF(osString, self, commonStrings.GET_INSTANCE)
        except Exception as e:
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.GET_INSTANCE, e)
        return self.genericOperatingSystem
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.logic.system.os.NoOperatingSystem import NoOperatingSystem


def _OperatingSystemFactory_instance():
    return OperatingSystemFactory()

lazy_static(OperatingSystemFactory, "instance", _OperatingSystemFactory_instance)

