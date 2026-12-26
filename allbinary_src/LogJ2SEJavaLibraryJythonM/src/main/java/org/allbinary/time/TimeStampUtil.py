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
# package org.allbinary.time

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import datetime
from ab.java.util.Calendar import Calendar
from ab.java.util.Date import Date

class SimpleDateFormat(object):
    @java_hints(pattern="str")
    def __init__(self, pattern):
        self.pattern = pattern.replace("yyyy", "%Y").replace("MM", "%m").replace("dd", "%d").replace("HH", "%H").replace("mm", "%M").replace("ss", "%S").replace("SSS", "%f")

    @java_hints(value="datetime.datetime")
    def format(self, value):
        pattern = self.pattern
        if "%f" in pattern:
            pattern = pattern.replace("%f", "{0:06d}".format(value.microsecond)[:3])
        return value.strftime(pattern)

from ab.java.lang.JavaRuntimeStatic import lazy_static


#ActualPlatform
class TimeStampUtil(object):
    instance = None

    def _init_fields(self):
        self.simpleDataFormat = SimpleDateFormat("yyyy-MM-dd HH:mm:ss.SSS")
    

    @staticmethod
    def getInstance():
        return TimeStampUtil.instance
    

    def __init__(self):
        TimeStampUtil._init_fields(self)
    

    def getAsString(self):
        calendar = Calendar.getInstance()
        date = calendar.getTime()
        return self.simpleDataFormat.format(date)
# from java.text.SimpleDateFormat import SimpleDateFormat
# from java.util.Calendar import Calendar
# from java.util.Date import Date


def _TimeStampUtil_instance():
    return TimeStampUtil()

lazy_static(TimeStampUtil, "instance", _TimeStampUtil_instance)

