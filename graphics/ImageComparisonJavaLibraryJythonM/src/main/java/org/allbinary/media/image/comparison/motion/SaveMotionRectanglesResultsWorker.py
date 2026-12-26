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
# package org.allbinary.media.image.comparison.motion

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.org.allbinary.media.image.comparison.motion.MotionRectanglesResultsListener import MotionRectanglesResultsListener


class SaveMotionRectanglesResultsWorker(MotionRectanglesResultsListener):
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "running" not in vars(self): self.running = False
        if "motionRectanglesVector" not in vars(self): self.motionRectanglesVector = None
    

    def __init__(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        SaveMotionRectanglesResultsWorker._init_fields(self)
        self.motionRectanglesVector = BasicArrayListD()
    

    def getMotionRectanglesVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.motionRectanglesVector
    

    @java_hints(motionRectanglesResultsEvent="MotionRectanglesResultsEvent")
    def onMotionRectanglesImageComparisonResultsEvent(self, motionRectanglesResultsEvent):
        self.getMotionRectanglesVector().add(motionRectanglesResultsEvent)
        self.run()
    

    @java_hints(allBinaryEventObject="AllBinaryEventObject")
    def onEvent(self, allBinaryEventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        self.onMotionRectanglesImageComparisonResultsEvent(allBinaryEventObject)
    

    def isRunning(self):
        with self._lock:
            return SaveMotionRectanglesResultsWorker.__dict__["_isRunning_unlocked"].__get__(self, SaveMotionRectanglesResultsWorker)()

    def _isRunning_unlocked(self):
        return self.running
    

    @java_hints(running="bool")
    def setRunning(self, running):
        with self._lock:
            return SaveMotionRectanglesResultsWorker.__dict__["_setRunning_unlocked"].__get__(self, SaveMotionRectanglesResultsWorker)(running)

    @java_hints(running="bool")
    def _setRunning_unlocked(self, running):
        self.running = running
    

    def run(self):
        from ab.org.allbinary.media.image.comparison.motion.MotionRectanglesImageInputOutput import MotionRectanglesImageInputOutput
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        try:
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.RUN)
            self.setRunning(True)
            timeHelper = TimeDelayHelper(1000)
            timeHelper.setStartTimeTNT()
            motionRectanglesResultsEvent = self.getMotionRectanglesVector().get(0)
            motionRectangles = motionRectanglesResultsEvent.getMotionRectangles()
            MotionRectanglesImageInputOutput().save(motionRectangles, motionRectanglesResultsEvent.getFrame())
            self.getMotionRectanglesVector().remove(motionRectangles)
            self.logUtil.putF((_js if [_js for _js in (CommonLabels.getInstance().ELAPSED,)][0] is not None else "null") + java_str(timeHelper.getElapsedTNT()), self, self.commonStrings.RUN)
            self.logUtil.putF(self.commonStrings.END, self, self.commonStrings.RUN)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.RUN, e)
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


