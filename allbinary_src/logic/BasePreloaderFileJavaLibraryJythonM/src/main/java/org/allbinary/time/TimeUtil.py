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

import datetime
from ab.java.util.Calendar import Calendar
from ab.java.util.Date import Date
from ab.java.lang.JavaRuntimeStatic import lazy_static


class TimeUtil(object):
    instance = None
    calendar = None
    

    @staticmethod
    def getInstance():
        return TimeUtil.instance
    

    def setCalendar(self, calendar, yearString, monthString, dayString, hourString):
        year = int(int(yearString))
        month = int(int(monthString))
        day = int(int(dayString))
        hour = int(int(hourString))
        calendar.set(year, month, day, hour, 0)
    

    def setCalendarWithTime(self, calendar, yearString, monthString, dayString, hourString, minuteString, secondString):
        year = int(int(yearString))
        month = int(int(monthString))
        day = int(int(dayString))
        hour = int(int(hourString))
        minute = int(int(minuteString))
        second = int(int(secondString))
        calendar.set(year, month, day, hour, minute, second)
    

    def setExpirationCalendar(self, calendar, yearsString, monthsString, daysString, hoursString, minutesString, secondsString):
        year = calendar.get(Calendar.YEAR) + int(int(yearsString))
        month = calendar.get(Calendar.MONTH) + int(int(monthsString))
        day = calendar.get(Calendar.DAY_OF_MONTH) + int(int(daysString))
        hour = calendar.get(Calendar.HOUR) + int(int(hoursString))
        minute = calendar.get(Calendar.MINUTE) + int(int(minutesString))
        second = calendar.get(Calendar.SECOND) + int(int(secondsString))
        calendar.set(year, month, day, hour, minute, second)
    

    def getTotalTime(self, yearString, monthString, dayString, hourString, minuteString, secondString):
        time = TimeUtil.calendar.getTimeInMillis()
        self.setExpirationCalendar(TimeUtil.calendar, yearString, monthString, dayString, hourString, minuteString, secondString)
        timeDelta = TimeUtil.calendar.getTimeInMillis()
        return timeDelta - time
# from java.util.Calendar import Calendar


def _TimeUtil_instance():
    return TimeUtil()

lazy_static(TimeUtil, "instance", _TimeUtil_instance)

def _TimeUtil_calendar():
    return Calendar.getInstance()

lazy_static(TimeUtil, "calendar", _TimeUtil_calendar)

