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
# package org.allbinary.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.canvas.BaseGameStatistics import BaseGameStatistics


#ActualPlatform
@java_inherited_overloads
class GameStatisticsFactory(BaseGameStatistics):
    instance = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("stringBuffer", None)
        vars(self).setdefault("lockObject", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.stringBuffer = StringMaker()
        self.lockObject = object()

    def __init__(self):
        GameStatisticsFactory._java_defaults(self)
        super(GameStatisticsFactory, self).__init__()
        GameStatisticsFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GameStatisticsFactory.instance
    

    @java_hints(string="str")
    def add(self, string):
        with java_monitor(self.lockObject):
            if self.stringBuffer.length() > 12000:
                self.stringBuffer.delete(0, self.stringBuffer.length())
                self.stringBuffer.append("Old Stats Cleared")
            self.stringBuffer.append(string)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        with java_monitor(self.lockObject):
            return unicode(StringMaker().append(java_super_call(super(GameStatisticsFactory, self), "toString")).append(unicode(self.stringBuffer)))

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker


def _GameStatisticsFactory_instance():
    return GameStatisticsFactory()

lazy_static(GameStatisticsFactory, "instance", _GameStatisticsFactory_instance)

