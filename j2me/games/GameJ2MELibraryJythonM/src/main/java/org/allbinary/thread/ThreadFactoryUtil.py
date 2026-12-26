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
# package org.allbinary.thread

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ThreadFactoryUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self):
        ThreadFactoryUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ThreadFactoryUtil.instance
    

    @java_hints(runnable="GameCanvasRunnableInterface")
    def getInstanceGameCanvasRunnable(self, runnable):
        from ab.org.allbinary.game.displayable.canvas.GameCanvasRunnableInterface import GameCanvasRunnableInterface
        return self.getInstanceType(runnable, runnable.getType())
    

    @java_hints(runnable="ABRunnable")
    def getInstanceForRunnable(self, runnable):
        return self.getInstanceType(runnable, runnable.getType())
    

    @java_hints(runnable="object", type_="int")
    def getInstanceType(self, runnable, type_):
        from ab.org.allbinary.thread.PrimaryThreadPool import PrimaryThreadPool
        from ab.org.allbinary.thread.PrimaryThreadPool import PrimaryThreadPool
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.canvas.RunnableCanvas import RunnableCanvas
        from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
        from ab.org.allbinary.game.displayable.canvas.DemoCanvas import DemoCanvas
        from ab.org.allbinary.game.displayable.canvas.RunnableCanvasSingleThreadStartRunnable import RunnableCanvasSingleThreadStartRunnable
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        if java_predicate(J2MEUtil, "isHTML"):
            if type_ == DemoCanvas.TYPE or type_ == AllBinaryGameCanvas.TYPE:
                demoGameSingleThreadStartRunnable = RunnableCanvasSingleThreadStartRunnable(runnable)
                PreLogUtil.put(unicode(StringMaker().append("Using Pseudo Thread for DemoCanvas/AllBinaryGameCanvas under PlayN/HTML5: ").append(StringUtil.getInstance().toString(runnable))), self, commonStrings.CONSTRUCTOR)
                primaryThreadPool = PrimaryThreadPool.getInstance()
                primaryThreadPool.runTask(demoGameSingleThreadStartRunnable)
            else:
                PreLogUtil.put(unicode(StringMaker().append("Using Pseudo Thread for Runnable under PlayN/HTML5: ").append(StringUtil.getInstance().toString(runnable))), self, commonStrings.CONSTRUCTOR)
                primaryThreadPool = PrimaryThreadPool.getInstance()
                primaryThreadPool.runTask(runnable)
        thread = JavaThread(target=runnable.run, name=unicode(runnable))
        self.logUtil.putF(unicode(thread), self, commonStrings.CONSTRUCTOR)
        return thread
    

    @java_hints(thread="JavaThread")
    def start(self, thread):
        thread.start()
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.canvas.RunnableCanvas import RunnableCanvas
# from org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
# from org.allbinary.game.displayable.canvas.DemoCanvas import DemoCanvas
# from org.allbinary.game.displayable.canvas.GameCanvasRunnableInterface import GameCanvasRunnableInterface
# from org.allbinary.game.displayable.canvas.RunnableCanvasSingleThreadStartRunnable import RunnableCanvasSingleThreadStartRunnable
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _ThreadFactoryUtil_instance():
    return ThreadFactoryUtil()

lazy_static(ThreadFactoryUtil, "instance", _ThreadFactoryUtil_instance)

