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
# package org.allbinary.input.automation.module

from __future__ import absolute_import, division, print_function, unicode_literals

import time
from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_predicate
import threading
from ab.org.allbinary.thread.RunnableInterface import RunnableInterface


class AbstractInputAutomationWorker(RunnableInterface):
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "index" not in vars(self): self.index = 0
        if "running" not in vars(self): self.running = False
        if "inputAutomationActionInterface" not in vars(self): self.inputAutomationActionInterface = None
        if "captureWorkerInterface" not in vars(self): self.captureWorkerInterface = None
        if "imageComparisonWorker" not in vars(self): self.imageComparisonWorker = None
        if "motionRectanglesWorker" not in vars(self): self.motionRectanglesWorker = None
        if "captureThread" not in vars(self): self.captureThread = None
    

    def __init__(self, inputAutomationActionInterface):
        AbstractInputAutomationWorker._init_fields(self)
    

    # throws Exception
    def setThread(self, thread):
        pass
    

    def isRunning(self):
        with self._lock:
            return AbstractInputAutomationWorker.__dict__["_isRunning_unlocked"].__get__(self, AbstractInputAutomationWorker)()

    def _isRunning_unlocked(self):
        return self.running
    

    def setRunning(self, running):
        with self._lock:
            return AbstractInputAutomationWorker.__dict__["_setRunning_unlocked"].__get__(self, AbstractInputAutomationWorker)(running)

    def _setRunning_unlocked(self, running):
        self.running = running
    

    def isAnyDataWorkerRunning(self):
        with self._lock:
            return AbstractInputAutomationWorker.__dict__["_isAnyDataWorkerRunning_unlocked"].__get__(self, AbstractInputAutomationWorker)()

    def _isAnyDataWorkerRunning_unlocked(self):
        if self.captureThread is not None and (self.captureThread.is_alive() or java_predicate(self.getCaptureWorker(), "isRunning") or java_predicate(self.getMotionRectanglesWorker(), "isRunning") or java_predicate(self.getImageComparisonWorker(), "isRunning")):
            return True
        return False
    

    # throws Exception
    def startDataWorkers(self):
        with self._lock:
            return AbstractInputAutomationWorker.__dict__["_startDataWorkers_unlocked"].__get__(self, AbstractInputAutomationWorker)()

    def _startDataWorkers_unlocked(self):
        if not (self.isAnyDataWorkerRunning()):
            self.captureThread = JavaThread(target=self.getCaptureWorker().run)
            self.logUtil.putF("Starting CaptureWorkers - Need more images - Thread State: " + unicode(self.captureThread.getState()), self, "startCaptureWorkers")
            self.captureThread.start()
    

    # throws Exception
    def waitForDataWorkers(self):
        with self._lock:
            return AbstractInputAutomationWorker.__dict__["_waitForDataWorkers_unlocked"].__get__(self, AbstractInputAutomationWorker)()

    def _waitForDataWorkers_unlocked(self):
        while self.isAnyDataWorkerRunning():
            self.logUtil.putF("Waiting", self, self.commonStrings.RUN)
            time.sleep((250) / 1000)
    

    # throws Exception
    def stopDataWorkers(self):
        self.getCaptureWorker().setRunning(False)
    

    # throws Exception
    def process(self):
        raise RuntimeError()
    

    def run(self):
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        try:
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.RUN)
            self.setRunning(True)
            timeHelper = TimeDelayHelper(1000)
            while java_predicate(self, "isRunning"):
                timeHelper.setStartTimeTNT()
                self.process()
                self.index += 1
                self.logUtil.putF(unicode(CommonLabels.getInstance().ELAPSED + timeHelper.getElapsedTNT()) + " Index: " + unicode(self.index), self, self.commonStrings.RUN)
            self.stopDataWorkers()
            self.waitForDataWorkers()
            self.logUtil.putF(self.commonStrings.END, self, self.commonStrings.RUN)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.RUN, e)
    

    def getInputAutomationActionInterface(self):
        return self.inputAutomationActionInterface
    

    def setInputAutomationActionInterface(self, inputAutomationActionInterface):
        self.inputAutomationActionInterface = inputAutomationActionInterface
    

    def getCaptureWorker(self):
        from ab.org.allbinary.input.media.image.capture.CaptureWorkerInterface import CaptureWorkerInterface
        return self.captureWorkerInterface
    

    def setCaptureWorker(self, captureWorkerInterface):
        from ab.org.allbinary.input.media.image.capture.CaptureWorkerInterface import CaptureWorkerInterface
        self.captureWorkerInterface = captureWorkerInterface
    

    def getImageComparisonWorker(self):
        from ab.org.allbinary.media.image.comparison.ImageComparisonWorker import ImageComparisonWorker
        return self.imageComparisonWorker
    

    def setImageComparisonWorker(self, imageComparisonWorker):
        from ab.org.allbinary.media.image.comparison.ImageComparisonWorker import ImageComparisonWorker
        self.imageComparisonWorker = imageComparisonWorker
    

    def getMotionRectanglesWorker(self):
        from ab.org.allbinary.media.image.comparison.motion.MotionRectanglesWorker import MotionRectanglesWorker
        return self.motionRectanglesWorker
    

    def setMotionRectanglesWorker(self, motionRectanglesWorker):
        from ab.org.allbinary.media.image.comparison.motion.MotionRectanglesWorker import MotionRectanglesWorker
        self.motionRectanglesWorker = motionRectanglesWorker
# from org.allbinary.input.media.image.capture.CaptureWorkerInterface import CaptureWorkerInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.media.image.comparison.ImageComparisonWorker import ImageComparisonWorker
# from org.allbinary.media.image.comparison.motion.MotionRectanglesWorker import MotionRectanglesWorker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


