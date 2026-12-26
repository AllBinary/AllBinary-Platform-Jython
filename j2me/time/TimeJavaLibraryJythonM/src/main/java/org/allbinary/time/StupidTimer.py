# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.time

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading


class StupidTimer(object):
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.thread.ThreadObjectUtil import ThreadObjectUtil
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.nullUtil = NullUtil.getInstance()
        self.threadObjectUtil = ThreadObjectUtil.getInstance()

    def __init__(self):
        StupidTimer._init_fields(self)
    

    @java_hints(visitorInterface="Visitor")
    def visitBool(self, visitorInterface):
        from ab.org.allbinary.logic.util.visitor.Visitor import Visitor
        result = visitorInterface.visit(self.nullUtil.NULL_OBJECT)
        result2 = result
        return result2
    

    # throws Exception
    @java_hints(visitorInterface="Visitor", timeDelayHelper="TimeDelayHelper")
    def visit(self, visitorInterface, timeDelayHelper):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.util.visitor.Visitor import Visitor
        tookTooLong = False
        WAITING_FOR = "Waiting for: "
        PreLogUtil.put(unicode(StringMaker().append(WAITING_FOR).append(StringUtil.getInstance().toString(visitorInterface))), self, self.commonStrings.VISIT)
        index = 0
        while self.visitBool(visitorInterface):
            if (index % 10 if index >= 0 else -(-index % 10)) == 0:
                PreLogUtil.put(unicode(StringMaker().append(WAITING_FOR).appendint(index)), self, self.commonStrings.VISIT)
            index = index + 1 if index != 2147483647 else -2147483648
            with java_monitor(self):
                self.threadObjectUtil.waitObjectFor(self, 1800)
            if java_predicate(timeDelayHelper, "isTimeTNT"):
                tookTooLong = True
                break
        if tookTooLong:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.VISIT, Exception(unicode(StringMaker().append("Took Too Long: ").append(StringUtil.getInstance().toString(visitorInterface)))))
        else:
            PreLogUtil.put(unicode(timeDelayHelper), self, self.commonStrings.VISIT)
    

    # throws Exception
    def stopWaiting(self):
        with java_monitor(self):
            self.threadObjectUtil.notifyObject(self)
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.util.visitor.Visitor import Visitor
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.thread.ThreadObjectUtil import ThreadObjectUtil


