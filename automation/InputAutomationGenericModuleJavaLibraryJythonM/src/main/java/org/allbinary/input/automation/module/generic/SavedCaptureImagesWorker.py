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
# package org.allbinary.input.automation.module.generic

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.input.media.image.capture.CaptureWorkerInterface import CaptureWorkerInterface
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


@java_inherited_overloads
class SavedCaptureImagesWorker(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicEventHandler, CaptureWorkerInterface))
    index = 0
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("running", False)
        vars(self).setdefault("screenScavangerRobot", None)
        vars(self).setdefault("savedCaptureGenericProfileDataWorkerType", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "running" not in vars(self): self.running = False
        if "screenScavangerRobot" not in vars(self): self.screenScavangerRobot = None
        if "savedCaptureGenericProfileDataWorkerType" not in vars(self): self.savedCaptureGenericProfileDataWorkerType = None
    

    @java_hints(savedCaptureGenericProfileDataWorkerType="SavedCaptureGenericProfileDataWorkerType")
    def __init__(self, savedCaptureGenericProfileDataWorkerType):
        SavedCaptureImagesWorker._java_defaults(self)
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.SavedCaptureGenericProfileDataWorkerType import SavedCaptureGenericProfileDataWorkerType
        from ab.org.allbinary.input.media.image.capture.ProcessingFrameIndexFactory import ProcessingFrameIndexFactory
        from ab.org.allbinary.input.media.image.capture.ScreenScavangerRobot import ScreenScavangerRobot
        super(SavedCaptureImagesWorker, self).__init__()
        SavedCaptureImagesWorker._init_fields(self)
        self.savedCaptureGenericProfileDataWorkerType = savedCaptureGenericProfileDataWorkerType
        self.screenScavangerRobot = ScreenScavangerRobot()
        SavedCaptureImagesWorker.index = ProcessingFrameIndexFactory.next()
    

    # throws Exception
    @java_hints(thread="JavaThread")
    def setThread(self, thread):
        pass
    

    def isRunning(self):
        with self._lock:
            return SavedCaptureImagesWorker.__dict__["_isRunning_unlocked"].__get__(self, SavedCaptureImagesWorker)()

    def _isRunning_unlocked(self):
        return self.running
    

    @java_hints(running="bool")
    def setRunning(self, running):
        with self._lock:
            return SavedCaptureImagesWorker.__dict__["_setRunning_unlocked"].__get__(self, SavedCaptureImagesWorker)(running)

    @java_hints(running="bool")
    def _setRunning_unlocked(self, running):
        self.running = running
    

    def run(self):
        from ab.java.io.File import File
        from ab.org.allbinary.input.media.image.capture.CapturedBufferedImagesCacheSingleton import CapturedBufferedImagesCacheSingleton
        from ab.org.allbinary.input.media.image.capture.CapturedImageWorkerResultsEvent import CapturedImageWorkerResultsEvent
        from ab.org.allbinary.logic.java.number.LongUtil import LongUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.media.MediaDataFactory import MediaDataFactory
        from ab.org.allbinary.media.image.cache.BufferedImageFrameCacheable import BufferedImageFrameCacheable
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        try:
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.RUN)
            self.setRunning(True)
            timeHelper = TimeDelayHelper(1000)
            while java_predicate(self, "isRunning"):
                timeHelper.setStartTimeTNT()
                frame = int(SavedCaptureImagesWorker.index)
                filePathStringBuffer = StringMaker()
                filePathStringBuffer.append(self.savedCaptureGenericProfileDataWorkerType.getPath())
                filePathStringBuffer.append(LongUtil.fillIn(unicode(frame)))
                filePathStringBuffer.append(MediaDataFactory.getInstance().JPG.getExtension())
                filePath = unicode(filePathStringBuffer)
                self.logUtil.putF("Loading Image File Path: " + (filePath if filePath is not None else "null"), self, self.commonStrings.RUN)
                file = File(filePath)
                if java_predicate(file, "isFile"):
                    bufferedImage = ImageIO.read(file)
                    SavedCaptureImagesWorker.index = SavedCaptureImagesWorker.index + 1 if SavedCaptureImagesWorker.index != 9223372036854775807 else -9223372036854775808
                    CapturedBufferedImagesCacheSingleton.getInstance().add(BufferedImageFrameCacheable(bufferedImage, frame))
                    capturedImageEvent = CapturedImageWorkerResultsEvent(self, frame, bufferedImage)
                    self.fireEvent(capturedImageEvent)
                else:
                    self.logUtil.putF("Could Not Load File: " + (filePath if filePath is not None else "null"), self, self.commonStrings.RUN)
                self.logUtil.putF((_js if [_js for _js in (CommonLabels.getInstance().ELAPSED,)][0] is not None else "null") + java_str(timeHelper.getElapsedTNT()), self, self.commonStrings.RUN)
                self.setRunning(False)
            self.logUtil.putF(self.commonStrings.END, self, self.commonStrings.RUN)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.RUN, e)
# from java.awt.image.BufferedImage import BufferedImage
# from java.io.File import File
# from javax.imageio.ImageIO import ImageIO
# from org.allbinary.input.automation.module.generic.configuration.profile.SavedCaptureGenericProfileDataWorkerType import SavedCaptureGenericProfileDataWorkerType
# from org.allbinary.input.media.image.capture.CapturedBufferedImagesCacheSingleton import CapturedBufferedImagesCacheSingleton
# from org.allbinary.input.media.image.capture.CapturedImageWorkerResultsEvent import CapturedImageWorkerResultsEvent
# from org.allbinary.input.media.image.capture.ProcessingFrameIndexFactory import ProcessingFrameIndexFactory
# from org.allbinary.input.media.image.capture.ScreenScavangerRobot import ScreenScavangerRobot
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.number.LongUtil import LongUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.visual.media.MediaDataFactory import MediaDataFactory
# from org.allbinary.media.image.cache.BufferedImageFrameCacheable import BufferedImageFrameCacheable
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


