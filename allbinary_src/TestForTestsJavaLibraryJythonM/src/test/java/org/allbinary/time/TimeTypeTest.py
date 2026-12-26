# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.time

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import datetime
from ab.java.util.Calendar import Calendar
from ab.org.allbinary.time.TimeTypeUtil import TimeTypeUtil


class TimeTypeTest(object):
    @java_inherited_overloads
    class TestableTimeTypeUtil(TimeTypeUtil):
        def _java_defaults(self):
            vars(self).setdefault("hour", 0)

        def _init_fields(self):
            if "hour" not in vars(self): self.hour = 0
        

        @java_hints(hour="int")
        def __init__(self, hour):
            TimeTypeTest.TestableTimeTypeUtil._java_defaults(self)
            super(TimeTypeTest.TestableTimeTypeUtil, self).__init__()
            TimeTypeTest.TestableTimeTypeUtil._init_fields(self)
            self.hour = hour
        

        def getHourOfDay(self):
            return self.hour
    

    @staticmethod
    @java_hints(hour="int")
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
        for h in [0, 1, 2, 3, 4, 5]:
            util = TimeTypeTest.TestableTimeTypeUtil(h)
            Assertions.assertTrue(java_predicate(util, "isNight"), "Expected night for hour=" + unicode(h))
    

    def isNight_returnsTrue_for_hours_greater_than_18(self):
        from ab.org.junit.jupiter.api.Assertions import Assertions
        from ab.org.junit.jupiter.api.DisplayName import DisplayName
        from ab.org.junit.jupiter.api.Test import Test
        for h in [19, 20, 21, 22, 23]:
            util = TimeTypeTest.TestableTimeTypeUtil(h)
            Assertions.assertTrue(java_predicate(util, "isNight"), "Expected night for hour=" + unicode(h))
    

    def isNight_returnsFalse_for_boundary_hours_6_and_18(self):
        from ab.org.junit.jupiter.api.Assertions import Assertions
        from ab.org.junit.jupiter.api.DisplayName import DisplayName
        from ab.org.junit.jupiter.api.Test import Test
        for h in [6, 18]:
            util = TimeTypeTest.TestableTimeTypeUtil(h)
            Assertions.assertFalse(java_predicate(util, "isNight"), "Expected day for boundary hour=" + unicode(h))
    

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
        for h in [0, 6, 12, 18, 23]:
            millis = TimeTypeTest.millisForHourLocal(h)
            Assertions.assertEquals(h, util.getHourOfDay(millis), "Hour mismatch for h=" + unicode(h))
    

    def isNight_long_expected_ranges(self):
        from ab.org.junit.jupiter.api.Assertions import Assertions
        from ab.org.junit.jupiter.api.DisplayName import DisplayName
        from ab.org.junit.jupiter.api.Test import Test
        util = TimeTypeUtil()
        for h in [0, 1, 2, 3, 4, 5, 19, 20, 21, 22, 23]:
            millis = TimeTypeTest.millisForHourLocal(h)
            Assertions.assertTrue(util.isNight(millis), "Expected night for hour=" + unicode(h))
        for h in [6, 7, 12, 18]:
            millis = TimeTypeTest.millisForHourLocal(h)
            Assertions.assertFalse(util.isNight(millis), "Expected day for hour=" + unicode(h))
    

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
        for h in [6, 18]:
            millis = TimeTypeTest.millisForHourLocal(h)
            Assertions.assertFalse(util.isNight(millis))
            Assertions.assertEquals(util.DAY, util.getNightOrDay(millis))
    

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


