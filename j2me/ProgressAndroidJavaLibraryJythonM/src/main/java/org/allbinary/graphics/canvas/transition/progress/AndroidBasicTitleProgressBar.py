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
# package org.allbinary.graphics.canvas.transition.progress

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.displayable.event.DisplayChangeEventListener import DisplayChangeEventListener
from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas


@java_inherited_overloads
class AndroidBasicTitleProgressBar(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(ProgressCanvas, DisplayChangeEventListener))
    RESOURCE = "ProgressImage"
    background = 0
    def _java_defaults(self):
        vars(self).setdefault("showTitleProgressBarRunnable", None)
        vars(self).setdefault("dismissTitleProgressBarRunnable", None)
        vars(self).setdefault("titleProgressDialogPortionSetProgressRunnable", None)
        vars(self).setdefault("titleProgressDialogSetProgressRunnable", None)
        vars(self).setdefault("midletActivity", None)
        vars(self).setdefault("portion", 0)
        vars(self).setdefault("IMAGE", None)
        vars(self).setdefault("image", None)
        vars(self).setdefault("animation", None)

    def _init_fields(self):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.AndroidUtil import AndroidUtil
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.thread.NullRunnable import NullRunnable
        self.showTitleProgressBarRunnable = NullRunnable.getInstance()
        self.dismissTitleProgressBarRunnable = NullRunnable.getInstance()
        self.titleProgressDialogPortionSetProgressRunnable = NullRunnable.getInstance()
        self.titleProgressDialogSetProgressRunnable = NullRunnable.getInstance()
        self.midletActivity = AndroidUtil.NULL_ACTIVITY
        self.portion = 0
        self.IMAGE = [None] * (4)
        self.image = NullImage.NULL_IMAGE
        self.animation = NullAnimationFactory.getFactoryInstance().getInstance(0)
    

    @java_hints(title="str", backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, title, backgroundBasicColor, foregroundBasicColor):
        AndroidBasicTitleProgressBar._java_defaults(self)
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEventHandler import DisplayChangeEventHandler
        super(AndroidBasicTitleProgressBar, self).__init__(title, backgroundBasicColor, foregroundBasicColor)
        AndroidBasicTitleProgressBar._init_fields(self)
        self.init()
        DisplayChangeEventHandler.getInstance().addListenerInterface(self)
        size = len(self.IMAGE)
        for index in range(0, size):
            self.IMAGE[index] = NullImage.NULL_IMAGE
    

    def init(self):
        from ab.org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
        from ab.org.allbinary.image.ImageCacheFactory import ImageCacheFactory
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        try:
            if AndroidBasicTitleProgressBar.background != 0:
                ResourceUtil.getInstance().addResource(AndroidBasicTitleProgressBar.RESOURCE, int(AndroidBasicTitleProgressBar.background))
                GameFeatureImageCacheFactory.init()
                self.image = ImageCacheFactory.getInstance().getWithKey(AndroidBasicTitleProgressBar.RESOURCE)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.INIT, e)
    

    @java_hints(activity="Activity")
    def initActivity(self, activity):
        from ab.org.allbinary.graphics.canvas.transition.progress.ShowTitleProgressBarRunnable import ShowTitleProgressBarRunnable
        from ab.org.allbinary.graphics.canvas.transition.progress.DismissTitleProgressBarRunnable import DismissTitleProgressBarRunnable
        from ab.org.allbinary.graphics.canvas.transition.progress.TitleProgressBarSetProgressRunnable import TitleProgressBarSetProgressRunnable
        from ab.org.allbinary.graphics.canvas.transition.progress.TitleProgressBarPortionSetProgressRunnable import TitleProgressBarPortionSetProgressRunnable
        from ab.android.app.Activity import Activity
        try:
            if self.midletActivity is not activity:
                self.midletActivity = activity
                self.showTitleProgressBarRunnable = ShowTitleProgressBarRunnable(self.midletActivity, self)
                self.dismissTitleProgressBarRunnable = DismissTitleProgressBarRunnable(self.midletActivity, self)
                self.titleProgressDialogSetProgressRunnable = TitleProgressBarSetProgressRunnable(self.midletActivity, self)
                self.titleProgressDialogPortionSetProgressRunnable = TitleProgressBarPortionSetProgressRunnable(self.midletActivity, self)
                self.loadProgressImages()
            self.updateCurrent()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.INIT, e)
    

    def updateCurrent(self):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.animation.image.ImageAnimation import ImageAnimation
        try:
            if not (java_predicate(self, "isBackground")):
                self.animation = NullAnimationFactory.getFactoryInstance().getInstance(0)
            elif AndroidBasicTitleProgressBar.background != 0:
                displayInfo = DisplayInfoSingleton.getInstance()
                currentImage = None
                if java_predicate(displayInfo, "isPortrait"):
                    currentImage = self.getImage(0)
                else:
                    currentImage = self.getImage(2)
                if currentImage is None:
                    self.animation = NullAnimationFactory.getFactoryInstance().getInstance(0)
                else:
                    self.animation = ImageAnimation(currentImage, AnimationBehavior.getInstance())
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.UPDATE, e)
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    @java_hints(displayChangeEvent="DisplayChangeEvent")
    def onDisplayChangeEvent(self, displayChangeEvent):
        from ab.org.allbinary.logic.java.exception.ExceptionUtil import ExceptionUtil
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
        try:
            self.loadProgressImages()
            self.updateCurrent()
        except Exception as e:
            self.logUtil.putF((self.commonStrings.EXCEPTION_LABEL if self.commonStrings.EXCEPTION_LABEL is not None else "null") + (_js if [_js for _js in (ExceptionUtil.getInstance().getStackTrace(e),)][0] is not None else "null"), self, self.canvasStrings.ON_DISPLAY_CHANGE_EVENT)
            self.animation = NullAnimationFactory.getFactoryInstance().getInstance(0)
    

    def loadProgressImages(self):
        from ab.org.allbinary.logic.java.exception.ExceptionUtil import ExceptionUtil
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        try:
            displayInfo = DisplayInfoSingleton.getInstance()
            lastWidth = displayInfo.getLastWidth()
            lastHeight = displayInfo.getLastHeight()
            if displayInfo.isPortraitWH(lastWidth, lastHeight):
                self.setImages(0, lastWidth, lastHeight)
            else:
                self.setImages(2, lastWidth, lastHeight)
        except ValueError as e:
            self.logUtil.putF("IllegalArgumentException " + (_js if [_js for _js in (ExceptionUtil.getInstance().getStackTrace(e),)][0] is not None else "null"), self, "loadProgressImages")
            self.animation = NullAnimationFactory.getFactoryInstance().getInstance(0)
        except Exception as e:
            self.logUtil.putF((self.commonStrings.EXCEPTION_LABEL if self.commonStrings.EXCEPTION_LABEL is not None else "null") + (_js if [_js for _js in (ExceptionUtil.getInstance().getStackTrace(e),)][0] is not None else "null"), self, "loadProgressImages")
            self.animation = NullAnimationFactory.getFactoryInstance().getInstance(0)
    

    def isInitialized(self):
        from ab.org.allbinary.AndroidUtil import AndroidUtil
        if self.midletActivity != AndroidUtil.NULL_ACTIVITY:
            return True
        else:
            return False
    

    def start(self):
        try:
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.START_METHOD_NAME)
            java_super_call(super(AndroidBasicTitleProgressBar, self), "start")
            self.midletActivity.runOnUiThread(self.showTitleProgressBarRunnable)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.START_METHOD_NAME, e)
    

    def end(self):
        try:
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.END_METHOD_NAME)
            self.midletActivity.runOnUiThread(self.dismissTitleProgressBarRunnable)
            java_super_call(super(AndroidBasicTitleProgressBar, self), "end")
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.END_METHOD_NAME, e)
    

    @java_hints(value="int", text="str", index="int")
    def addEarlyPortion(self, value, text, index):
        from ab.org.allbinary.AndroidUtil import AndroidUtil
        try:
            self.portion = value
            java_super_call(super(AndroidBasicTitleProgressBar, self), "addEarlyPortion", value, text, index)
            if self.midletActivity != AndroidUtil.NULL_ACTIVITY:
                self.midletActivity.runOnUiThread(self.titleProgressDialogPortionSetProgressRunnable)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.ADD_PORTION, e)
    

    @java_hints(value="int", text="str", index="int")
    def addPortion(self, value, text, index):
        try:
            self.portion = value
            java_super_call(super(AndroidBasicTitleProgressBar, self), "addPortion", value, text, index)
            self.midletActivity.runOnUiThread(self.titleProgressDialogPortionSetProgressRunnable)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.ADD_PORTION, e)
    

    @java_hints(value="int", text="str")
    def addNormalPortion(self, value, text):
        try:
            self.portion = value
            java_super_call(super(AndroidBasicTitleProgressBar, self), "addNormalPortion", value, text)
            self.midletActivity.runOnUiThread(self.titleProgressDialogPortionSetProgressRunnable)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.ADD_PORTION, e)
    

    @java_hints(value="int")
    def setValue(self, value):
        try:
            java_super_call(super(AndroidBasicTitleProgressBar, self), "setValue", value)
            self.midletActivity.runOnUiThread(self.titleProgressDialogSetProgressRunnable)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "setValue", e)
    

    def waitUntilDisplayed(self):
        pass
    

    # throws Exception
    @java_hints(index="int", lastWidth="int", lastHeight="int")
    def setImages(self, index, lastWidth, lastHeight):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        from ab.org.allbinary.image.ImageCacheFactory import ImageCacheFactory
        from ab.org.allbinary.media.image.ImageScaleUtil import ImageScaleUtil
        image = self.image
        if image is not NullImage.NULL_IMAGE:
            if Features.getInstance().isFeature(MainFeatureFactory.getInstance().FULL_SCREEN):
                if self.IMAGE[index] is NullImage.NULL_IMAGE:
                    self.IMAGE.__setitem__(index, ImageScaleUtil.getInstance().createImage2(ImageCacheFactory.getInstance(), image, float(lastWidth), float(image.getWidth()), float(lastHeight) - 20.0, float(image.getHeight()), False))
            else:
                nextIndex = (_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                if self.IMAGE[nextIndex] is NullImage.NULL_IMAGE:
                    self.IMAGE.__setitem__(nextIndex, ImageScaleUtil.getInstance().createImage2(ImageCacheFactory.getInstance(), image, float(lastWidth), float(image.getWidth()), float(lastHeight) - 28.0, float(image.getHeight()), False))
    

    # throws Exception
    @java_hints(graphics="Graphics")
    def initOpenGL(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
        from ab.org.allbinary.image.PreResourceImageUtil import PreResourceImageUtil
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.INIT)
        self.image = GameFeatureImageCacheFactory.getInstance().getWithKey(AndroidBasicTitleProgressBar.RESOURCE)
        preResourceImageUtil = PreResourceImageUtil.getInstance()
        size = len(self.IMAGE)
        for index in range(0, size):
            if self.IMAGE[index] is not NullImage.NULL_IMAGE:
                self.IMAGE.__setitem__(index, preResourceImageUtil.encapsulate(self.IMAGE[index]))
        self.updateCurrent()
    

    # throws Exception
    @java_hints(graphics="Graphics")
    def update(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
        from ab.org.allbinary.image.PreResourceImageUtil import PreResourceImageUtil
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.UPDATE)
        self.initOpenGL(graphics)
        self.image = GameFeatureImageCacheFactory.getInstance().getWithKey(AndroidBasicTitleProgressBar.RESOURCE)
        preResourceImageUtil = PreResourceImageUtil.getInstance()
        size = len(self.IMAGE)
        for index in range(0, size):
            if self.IMAGE[index] is not NullImage.NULL_IMAGE:
                preResourceImageUtil.update(graphics, self.IMAGE[index])
    

    # throws Exception
    @java_hints(index="int")
    def getImage(self, index):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        image = NullImage.NULL_IMAGE
        if Features.getInstance().isFeature(MainFeatureFactory.getInstance().FULL_SCREEN):
            image = self.IMAGE[index]
        else:
            image = self.IMAGE[index + 1]
        return image
    

    @java_hints(graphics="Graphics")
    def paint2(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        try:
            self.animation.paintXY(graphics, 0, 20)
            java_super_call(super(AndroidBasicTitleProgressBar, self), "paint2", graphics)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.canvasStrings.PAINT, e)
    

    @staticmethod
    @java_hints(background="int")
    def setBackgroundResource(background):
        AndroidBasicTitleProgressBar.background = background
    

    @java_hints(background="bool")
    def setBackground(self, background):
        java_super_call(super(AndroidBasicTitleProgressBar, self), "setBackground", background)
        self.updateCurrent()
    

    @java_hints(portion="int")
    def setPortion(self, portion):
        self.portion = portion
    

    def getPortion(self):
        return self.portion
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from android.app.Activity import Activity
# from org.allbinary.AndroidUtil import AndroidUtil
# from org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
# from org.allbinary.image.PreResourceImageUtil import PreResourceImageUtil
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.java.exception.ExceptionUtil import ExceptionUtil
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
# from org.allbinary.graphics.displayable.event.DisplayChangeEventHandler import DisplayChangeEventHandler
# from org.allbinary.image.ImageCacheFactory import ImageCacheFactory
# from org.allbinary.media.image.ImageScaleUtil import ImageScaleUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.animation.image.ImageAnimation import ImageAnimation
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.thread.ARunnable import ARunnable
# from org.allbinary.thread.NullRunnable import NullRunnable


