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
# package org.allbinary.media.image.comparison

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.input.media.image.capture.CapturedImageWorkerResultsListener import CapturedImageWorkerResultsListener
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


@java_inherited_overloads
class ImageComparisonWorker(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicEventHandler, CapturedImageWorkerResultsListener))
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("bufferedImageVector", None)
        vars(self).setdefault("imageComparatorConstraintsInterface", None)
        vars(self).setdefault("imageComparator", None)
        vars(self).setdefault("running", False)
        vars(self).setdefault("index2", 0)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.bufferedImageVector = BasicArrayListD()
        if "imageComparatorConstraintsInterface" not in vars(self): self.imageComparatorConstraintsInterface = None
        if "imageComparator" not in vars(self): self.imageComparator = None
        if "running" not in vars(self): self.running = False
        if "index2" not in vars(self): self.index2 = 0
    

    @java_hints(imageComparatorConstraintsInterface="ImageComparatorConstraintsInterface")
    def __init__(self, imageComparatorConstraintsInterface):
        ImageComparisonWorker._java_defaults(self)
        from ab.org.allbinary.media.image.comparison.ImageComparator import ImageComparator
        super(ImageComparisonWorker, self).__init__()
        ImageComparisonWorker._init_fields(self)
        self.imageComparatorConstraintsInterface = imageComparatorConstraintsInterface
        self.imageComparator = ImageComparator(imageComparatorConstraintsInterface)
    

    def isRunning(self):
        with self._lock:
            return ImageComparisonWorker.__dict__["_isRunning_unlocked"].__get__(self, ImageComparisonWorker)()

    def _isRunning_unlocked(self):
        return self.running
    

    @java_hints(running="bool")
    def setRunning(self, running):
        with self._lock:
            return ImageComparisonWorker.__dict__["_setRunning_unlocked"].__get__(self, ImageComparisonWorker)(running)

    @java_hints(running="bool")
    def _setRunning_unlocked(self, running):
        self.running = running
    

    @java_hints(capturedImageWorkerResultsEvent="CapturedImageWorkerResultsEvent")
    def onCaptureEvent(self, capturedImageWorkerResultsEvent):
        with self._lock:
            return ImageComparisonWorker.__dict__["_onCaptureEvent_unlocked"].__get__(self, ImageComparisonWorker)(capturedImageWorkerResultsEvent)

    @java_hints(capturedImageWorkerResultsEvent="CapturedImageWorkerResultsEvent")
    def _onCaptureEvent_unlocked(self, capturedImageWorkerResultsEvent):
        from ab.org.allbinary.input.media.image.capture.CapturedImageWorkerResultsEvent import CapturedImageWorkerResultsEvent
        self.bufferedImageVector.add(capturedImageWorkerResultsEvent)
        if self.bufferedImageVector.size() > 1:
            self.run()
    

    @java_hints(allBinaryEventObject="AllBinaryEventObject")
    def onEvent(self, allBinaryEventObject):
        with self._lock:
            return ImageComparisonWorker.__dict__["_onEvent_unlocked"].__get__(self, ImageComparisonWorker)(allBinaryEventObject)

    @java_hints(allBinaryEventObject="AllBinaryEventObject")
    def _onEvent_unlocked(self, allBinaryEventObject):
        from ab.org.allbinary.input.media.image.capture.CapturedImageWorkerResultsEvent import CapturedImageWorkerResultsEvent
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        self.onCaptureEvent(allBinaryEventObject)
    

    def run(self):
        from ab.org.allbinary.media.image.comparison.ImageComparisonResultFrameCacheable import ImageComparisonResultFrameCacheable
        from ab.org.allbinary.media.image.comparison.ImageComparisonResultCacheSingleton import ImageComparisonResultCacheSingleton
        from ab.org.allbinary.media.image.comparison.ImageComparisonResultsEvent import ImageComparisonResultsEvent
        from ab.org.allbinary.input.media.image.capture.CapturedImageWorkerResultsEvent import CapturedImageWorkerResultsEvent
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        try:
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.RUN)
            self.setRunning(True)
            timeHelper = TimeDelayHelper(1000)
            timeHelper.setStartTimeTNT()
            if self.imageComparatorConstraintsInterface.isFrameAllowed(self.index2):
                capturedImageWorkerResultsEvent = [None] * (2)
                capturedImageWorkerResultsEvent[0] = self.bufferedImageVector.get(0)
                capturedImageWorkerResultsEvent[1] = self.bufferedImageVector.get(1)
                if self.imageComparatorConstraintsInterface.isImageValid(capturedImageWorkerResultsEvent[0].getBufferedImage()) and self.imageComparatorConstraintsInterface.isImageValid(capturedImageWorkerResultsEvent[1].getBufferedImage()):
                    imageComparisonResult = self.imageComparator.compare(capturedImageWorkerResultsEvent[0].getBufferedImage(), capturedImageWorkerResultsEvent[1].getBufferedImage(), capturedImageWorkerResultsEvent[0].getFrame(), capturedImageWorkerResultsEvent[1].getFrame(), 0)
                    frame = capturedImageWorkerResultsEvent[1].getFrame()
                    imageComparisonResultFrameCacheable = ImageComparisonResultFrameCacheable(imageComparisonResult, frame)
                    ImageComparisonResultCacheSingleton.getInstance().add(imageComparisonResultFrameCacheable)
                    self.fireEvent(ImageComparisonResultsEvent(self, imageComparisonResult))
                    self.logUtil.putF(unicode(StringMaker().append("Image Comparison Result: ").append(unicode(imageComparisonResult)).append(" for frame: ").appendlong(frame)), self, self.commonStrings.RUN)
                else:
                    self.logUtil.putF("An Image Was Not Valid: Image Worker Event Processing terminated", self, self.commonStrings.RUN)
            self.bufferedImageVector.remove(0)
            self.index2 = self.index2 + 1 if self.index2 != 2147483647 else -2147483648
            message = unicode(StringMaker().append("Frame: ").appendint(self.index2).append(CommonLabels.getInstance().ELAPSED).appendlong(int(timeHelper.getElapsedTNT())))
            self.logUtil.putF(message, self, self.commonStrings.RUN)
            self.setRunning(False)
            self.logUtil.putF(self.commonStrings.END, self, self.commonStrings.RUN)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.RUN, e)
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.input.media.image.capture.CapturedImageWorkerResultsEvent import CapturedImageWorkerResultsEvent
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


