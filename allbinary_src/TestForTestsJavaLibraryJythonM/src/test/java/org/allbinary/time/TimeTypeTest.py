# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.time

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
import datetime
from ab.java.util.Calendar import Calendar
from ab.java.util.Date import Date
from ab.org.allbinary.time.TimeTypeUtil import TimeTypeUtil


class TimeTypeTest(object):
    @java_inherited_overloads
    class TestableTimeTypeUtil(TimeTypeUtil):
        def _java_defaults(self):
            vars(self).setdefault("hour", 0)

        def _init_fields(self):
            if "hour" not in vars(self): self.hour = 0
        

        def __init__(self, hour):
            TimeTypeTest.TestableTimeTypeUtil._java_defaults(self)
            super(TimeTypeTest.TestableTimeTypeUtil, self).__init__()
            TimeTypeTest.TestableTimeTypeUtil._init_fields(self)
            self.hour = hour
        

        def getHourOfDay(self):
            return self.hour
    

    @staticmethod
    def millisForHourLocal(hour):
        cal = Calendar.getInstance()
        cal.set(Calendar.HOUR_OF_DAY, hour)
        cal.set(Calendar.MINUTE, 0)
        cal.set(Calendar.SECOND, 0)
        cal.set(Calendar.MILLISECOND, 0)
        return cal.getTimeInMillis()
    

    def isNight_returnsTrue_for_hours_less_than_6(self):
        from ab.org.junit.jupiter.api.Assertions import Assertions
        from ab.org.junit.jupiter.api.DisplayName import DisplayName
        from ab.org.junit.jupiter.api.Test import Test
        """Otherwise - statement - ForEachStmt"""
    

    def isNight_returnsTrue_for_hours_greater_than_18(self):
        from ab.org.junit.jupiter.api.Assertions import Assertions
        from ab.org.junit.jupiter.api.DisplayName import DisplayName
        from ab.org.junit.jupiter.api.Test import Test
        """Otherwise - statement - ForEachStmt"""
    

    def isNight_returnsFalse_for_boundary_hours_6_and_18(self):
        from ab.org.junit.jupiter.api.Assertions import Assertions
        from ab.org.junit.jupiter.api.DisplayName import DisplayName
        from ab.org.junit.jupiter.api.Test import Test
        """Otherwise - statement - ForEachStmt"""
    

    def getNightOrDay_returns_expected_label(self):
        from ab.org.junit.jupiter.api.Assertions import Assertions
        from ab.org.junit.jupiter.api.DisplayName import DisplayName
        from ab.org.junit.jupiter.api.Test import Test
        nightUtil = TimeTypeTest.TestableTimeTypeUtil(0)
        Assertions.assertEquals(nightUtil.NIGHT, nightUtil.getNightOrDay())
        dayUtil = TimeTypeTest.TestableTimeTypeUtil(12)
        Assertions.assertEquals(dayUtil.DAY, dayUtil.getNightOrDay())
    

    def getHourOfDay_long_converts_epoch_to_local_hour(self):
        from ab.org.junit.jupiter.api.Assertions import Assertions
        from ab.org.junit.jupiter.api.DisplayName import DisplayName
        from ab.org.junit.jupiter.api.Test import Test
        util = TimeTypeUtil()
        """Otherwise - statement - ForEachStmt"""
    

    def isNight_long_expected_ranges(self):
        from ab.org.junit.jupiter.api.Assertions import Assertions
        from ab.org.junit.jupiter.api.DisplayName import DisplayName
        from ab.org.junit.jupiter.api.Test import Test
        util = TimeTypeUtil()
        """Otherwise - statement - ForEachStmt"""
        """Otherwise - statement - ForEachStmt"""
    

    def getNightOrDay_long_consistency(self):
        from ab.org.junit.jupiter.api.Assertions import Assertions
        from ab.org.junit.jupiter.api.DisplayName import DisplayName
        from ab.org.junit.jupiter.api.Test import Test
        util = TimeTypeUtil()
        nightMillis = TimeTypeTest.millisForHourLocal(0)
        dayMillis = TimeTypeTest.millisForHourLocal(12)
        Assertions.assertEquals(util.NIGHT, util.getNightOrDay(nightMillis))
        Assertions.assertEquals(util.DAY, util.getNightOrDay(dayMillis))
    

    def boundaries_day_for_long_based_api(self):
        from ab.org.junit.jupiter.api.Assertions import Assertions
        from ab.org.junit.jupiter.api.DisplayName import DisplayName
        from ab.org.junit.jupiter.api.Test import Test
        util = TimeTypeUtil()
        """Otherwise - statement - ForEachStmt"""
    

    def constants_accessible_and_stable(self):
        from ab.org.junit.jupiter.api.Assertions import Assertions
        from ab.org.junit.jupiter.api.DisplayName import DisplayName
        from ab.org.junit.jupiter.api.Test import Test
        util = TimeTypeUtil()
        Assertions.assertEquals("Night", util.NIGHT)
        Assertions.assertEquals("Day", util.DAY)
    

    def getInstance_returns_same_singleton(self):
        from ab.org.junit.jupiter.api.Assertions import Assertions
        from ab.org.junit.jupiter.api.DisplayName import DisplayName
        from ab.org.junit.jupiter.api.Test import Test
        a = TimeTypeUtil.getInstance()
        b = TimeTypeUtil.getInstance()
        Assertions.assertSame(a, b)
# from java.util.Calendar import Calendar
# from org.junit.jupiter.api.Assertions import Assertions
# from org.junit.jupiter.api.DisplayName import DisplayName
# from org.junit.jupiter.api.Test import Test


