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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import datetime
from ab.java.util.Date import Date
from ab.java.lang.JavaRuntimeStatic import lazy_static


#ActualPlatform
class TimeStampUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return TimeStampUtil.instance
    

    def __init__(self):
        pass
    

    def getAsString(self):
        from ab.com.google.gwt.i18n.client.DateTimeFormat import DateTimeFormat
        simpleDataFormat = DateTimeFormat.getFormat("yyyy-MM-dd HH:mm:ss.SSS")
        date = Date()
        return simpleDataFormat.format(date)
# from com.google.gwt.i18n.client.DateTimeFormat import DateTimeFormat
# from java.util.Date import Date


def _TimeStampUtil_instance():
    return TimeStampUtil()

lazy_static(TimeStampUtil, "instance", _TimeStampUtil_instance)

