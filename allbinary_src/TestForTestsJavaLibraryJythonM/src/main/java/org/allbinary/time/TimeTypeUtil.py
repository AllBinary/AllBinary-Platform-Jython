# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.time

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import datetime
from ab.java.util.Calendar import Calendar
from ab.java.util.TimeZone import TimeZone
from ab.java.lang.JavaRuntimeStatic import lazy_static


class TimeTypeUtil(object):
    instance = None

    def _init_fields(self):
        self.NIGHT = "Night"
        self.DAY = "Day"

    def __init__(self):
        TimeTypeUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return TimeTypeUtil.instance
    

    def isNight_j0(self):
        hoursOfDay = self.getHourOfDay()
        return hoursOfDay < 6 or hoursOfDay > 18
    

    def getHourOfDay_j0(self):
        calendar = Calendar.getInstance()
        return calendar.get(Calendar.HOUR_OF_DAY)
    

    def getNightOrDay_j0(self):
        return (self.NIGHT if java_predicate(self, "isNight") else self.DAY)
    

    @java_hints(timeInMillis="long")
    def getHourOfDay_j1(self, timeInMillis):
        calendar = Calendar.getInstance()
        calendar.setTimeInMillis(timeInMillis)
        return calendar.get(Calendar.HOUR_OF_DAY)

    def getHourOfDay(self, *args):
        implementation = TimeTypeUtil.__dict__.get("getHourOfDay_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, TimeTypeUtil)(*args)
        return super(TimeTypeUtil, self).getHourOfDay(*args)
    

    @java_hints(timeInMillis="long")
    def isNight_j1(self, timeInMillis):
        hoursOfDay = self.getHourOfDay(timeInMillis)
        return hoursOfDay < 6 or hoursOfDay > 18

    def isNight(self, *args):
        implementation = TimeTypeUtil.__dict__.get("isNight_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, TimeTypeUtil)(*args)
        return super(TimeTypeUtil, self).isNight(*args)
    

    @java_hints(timeInMillis="long")
    def getNightOrDay_j1(self, timeInMillis):
        return (self.NIGHT if self.isNight(timeInMillis) else self.DAY)

    def getNightOrDay(self, *args):
        implementation = TimeTypeUtil.__dict__.get("getNightOrDay_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, TimeTypeUtil)(*args)
        return super(TimeTypeUtil, self).getNightOrDay(*args)
# from java.util.Calendar import Calendar
# from java.util.TimeZone import TimeZone


def _TimeTypeUtil_instance():
    return TimeTypeUtil()

lazy_static(TimeTypeUtil, "instance", _TimeTypeUtil_instance)

