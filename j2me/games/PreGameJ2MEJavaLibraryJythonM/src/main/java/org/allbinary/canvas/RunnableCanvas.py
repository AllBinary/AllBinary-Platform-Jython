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

import time
from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
from ab.org.allbinary.thread.RunnableInterface import RunnableInterface


@java_inherited_overloads
class RunnableCanvas(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(MyCanvas, RunnableInterface))
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("nullUtil", None)
        vars(self).setdefault("stdUtil", None)
        vars(self).setdefault("systemWrapper", None)
        vars(self).setdefault("tsUtil", None)
        vars(self).setdefault("thread", None)
        vars(self).setdefault("currentThread", None)
        vars(self).setdefault("running", False)
        vars(self).setdefault("loopTimeHelper", None)
        vars(self).setdefault("runnableCanvasRefreshHelper", None)
        vars(self).setdefault("commonLabels", None)
        vars(self).setdefault("threadObjectUtil", None)
        vars(self).setdefault("SET_RUNNING", None)
        vars(self).setdefault("IS_RUNNING", None)
        vars(self).setdefault("THREAD", None)
        vars(self).setdefault("NOT_EQUAL", None)
        vars(self).setdefault("PAUSE_SLEEP", None)
        vars(self).setdefault("START_PAUSE", None)
        vars(self).setdefault("END_PAUSE", None)
        vars(self).setdefault("PROCESS_LOOP_SLEEP", None)
        vars(self).setdefault("pauseWait", 0)
        vars(self).setdefault("notified", False)

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.game.displayable.canvas.NullWaitGameRunnable import NullWaitGameRunnable
        from ab.org.allbinary.logic.ABSystemWrapper import ABSystemWrapper
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.thread.NullThread import NullThread
        from ab.org.allbinary.thread.ThreadObjectUtil import ThreadObjectUtil
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.nullUtil = NullUtil.getInstance()
        self.stdUtil = StdUtil.getInstance()
        self.systemWrapper = ABSystemWrapper.getInstance()
        self.tsUtil = TsUtil.getInstance()
        self.thread = NullThread.NULL_THREAD
        self.currentThread = NullThread.NULL_THREAD
        if "running" not in vars(self): self.running = False
        self.loopTimeHelper = TimeDelayHelper(NullWaitGameRunnable.getInstance().WAIT)
        self.runnableCanvasRefreshHelper = Processor.getInstance()
        self.commonLabels = CommonLabels.getInstance()
        self.threadObjectUtil = ThreadObjectUtil.getInstance()
        self.SET_RUNNING = "setRunning"
        self.IS_RUNNING = "isRunning"
        self.THREAD = "Thread: "
        self.NOT_EQUAL = " != "
        self.PAUSE_SLEEP = "pause sleep"
        self.START_PAUSE = "start pause - game thread sleep at: "
        self.END_PAUSE = "end pause - game thread sleep at: "
        self.PROCESS_LOOP_SLEEP = "processLoopSleep"
        self.pauseWait = 0
        self.notified = False
    

    @java_hints(commandListener="CommandListener", childNameList="BasicArrayList", hasParam="bool")
    def __init__(self, commandListener, childNameList, hasParam):
        RunnableCanvas._java_defaults(self)
        from ab.org.allbinary.canvas.RunnableCanvasRefreshHelper import RunnableCanvasRefreshHelper
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        super(RunnableCanvas, self).__init__(CommonStrings.getInstance().UNKNOWN, childNameList)
        RunnableCanvas._init_fields(self)
        self.logUtil.putF(unicode(StringMaker().append("RunnableCanvas delay: ").appendint(self.loopTimeHelper.delay)), self, self.commonStrings.CONSTRUCTOR)
        self.runnableCanvasRefreshHelper = RunnableCanvasRefreshHelper(self)
        if commandListener is not None:
            self.initCommands(commandListener)
        elif hasParam:
            self.logUtil.putF("commandListener was null", self, "initCommands")
    

    @java_hints(cmdListener="CommandListener")
    def initCommands(self, cmdListener):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        self.logUtil.putF(self.commonStrings.NOT_IMPLEMENTED, self, "initCommands")
    

    def isMainCanvas(self):
        if self.getCustomCommandListener() is not None:
            return True
        else:
            return False
    

    @java_hints(thread="JavaThread")
    def setThread(self, thread):
        self.thread = thread
    

    @java_hints(running="bool")
    def setRunning(self, running):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.thread.NullThread import NullThread
        self.running = running
        if not (self.running):
            self.thread = NullThread.NULL_THREAD
            with java_monitor(self):
                self.threadObjectUtil.notifyObject(self)
        self.logUtil.putF(unicode(StringMaker().append(self.IS_RUNNING).appendboolean(self.running)), self, self.SET_RUNNING)
    

    def isRunning(self):
        with self._lock:
            return RunnableCanvas.__dict__["_isRunning_unlocked"].__get__(self, RunnableCanvas)()

    def _isRunning_unlocked(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        if self.thread is self.currentThread:
            return self.running
        else:
            stringBuffer = StringMaker()
            stringBuffer.append(self.THREAD)
            if self.thread is not None:
                stringBuffer.append(unicode(self.thread))
            stringBuffer.append(self.NOT_EQUAL)
            if self.currentThread is not None:
                stringBuffer.append(StringUtil.getInstance().toString(self.currentThread))
            self.logUtil.putF(unicode(stringBuffer), self, self.IS_RUNNING)
            return False
    

    def getLoopTimeHelperP(self):
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        return self.loopTimeHelper
    

    @java_hints(wait="int")
    def setWait(self, wait):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.loopTimeHelper.delay = wait
        self.pauseWait = (_jw if [_jw for _jw in (wait * 3,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        self.logUtil.putF(unicode(StringMaker().append("setWait - delay: ").appendint(self.loopTimeHelper.delay)), self, self.commonStrings.CONSTRUCTOR)
    

    def getWait(self):
        return self.loopTimeHelper.delay
    

    def setCurrentThread(self):
        self.currentThread = threading.current_thread()
    

    def setCurrentThreadFake(self):
        self.currentThread = self.thread
    

    def showNotify(self):
        try:
            self.stopWaiting()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "showNotify", e)
    _declared_showNotify = showNotify
    def showNotify(self, *args, **kwargs):
        if len(args) + len(kwargs) == 0 and (kwargs or (True)): return RunnableCanvas._declared_showNotify(self, *args, **kwargs)
        return super(RunnableCanvas, self).showNotify(*args, **kwargs)
    

    # throws Exception
    def stopWaiting(self):
        self.notified = True
        with java_monitor(self):
            self.threadObjectUtil.notifyObject(self)
        self.repaint()
    

    # throws Exception
    @java_hints(wait="long")
    def waitOnNotify(self, wait):
        with self._lock:
            return RunnableCanvas.__dict__["_waitOnNotify_unlocked"].__get__(self, RunnableCanvas)(wait)

    @java_hints(wait="long")
    def _waitOnNotify_unlocked(self, wait):
        if not (self.notified):
            if wait > 0:
                self.threadObjectUtil.waitObjectFor(self, wait)
            else:
                self.threadObjectUtil.waitObject(self)
    

    # throws Exception
    def processSleep(self):
        time.sleep((self.pauseWait) / 1000)
    

    def isPausable(self):
        return False
    

    # throws Exception
    @java_hints(sleep="long")
    def processGameSleep(self, sleep):
        time.sleep((sleep) / 1000)
    

    # throws Exception
    def processLoopSleep(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.runnableCanvasRefreshHelper.process()
        if java_predicate(self, "isPaused"):
            stringMaker = StringMaker()
            if java_predicate(self, "isRunning") and not (java_predicate(self, "isSingleThread")):
                stringMaker.delete(0, stringMaker.length())
                currentTimeMillis = self.systemWrapper.currentTimeMillis()
                self.logUtil.putF(unicode(stringMaker.append(self.START_PAUSE).appendlong(currentTimeMillis).append(self.PAUSE_SLEEP).appendlong(self.pauseWait)), self, self.PROCESS_LOOP_SLEEP)
                while java_predicate(self, "isPaused") and java_predicate(self, "isRunning") and not (java_predicate(self, "isSingleThread")):
                    self.processSleep()
                    if not (java_predicate(self, "isPausable")):
                        stringMaker.delete(0, stringMaker.length())
                        self.logUtil.putF(unicode(stringMaker.append(self.END_PAUSE).appendlong(currentTimeMillis)), self, self.PROCESS_LOOP_SLEEP)
                        return
        elapsedTime = self.loopTimeHelper.getElapsedTNT()
        wait = self.loopTimeHelper.delay
        if elapsedTime > wait:
            elapsedTime = wait
        else:
            self.processGameSleep((_jw if [_jw for _jw in (wait - elapsedTime,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000))
    

    def isSingleThread(self):
        return False
    

    def run(self):
        self.setCurrentThread()
    

    # throws Exception
    def end2(self):
        pass
    

    def getType(self):
        return -1
# from javax.microedition.lcdui.CommandListener import CommandListener
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.game.displayable.canvas.NullWaitGameRunnable import NullWaitGameRunnable
# from org.allbinary.logic.ABSystemWrapper import ABSystemWrapper
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.thread.NullThread import NullThread
# from org.allbinary.thread.ThreadObjectUtil import ThreadObjectUtil
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.BasicArrayList import BasicArrayList
from ab.org.allbinary.canvas.Processor import Processor


