# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.opengles

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLUtil(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.opengles.renderer.RendererStrings import RendererStrings
        from ab.org.allbinary.image.PreResourceImageUtil import PreResourceImageUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.thread.SynchObject import SynchObject
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.renderStrings = RendererStrings.getInstance()
        self.canvasStrings = CanvasStrings.getInstance()
        self.displayInfoSingleton = DisplayInfoSingleton.getInstance()
        self.preResourceImageUtil = PreResourceImageUtil.getInstance()
        self.lockObject = SynchObject()
        self.anyType = SynchObject()
        self.list_ = BasicArrayListD()
        self.runnableList = BasicArrayListD()
        self.created = False
        self.surfaceCreatedAndInitialized = False

    def __init__(self):
        OpenGLUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return OpenGLUtil.instance
    

    @java_hints(gl="GL10")
    def onSurfaceCreated_j1(self, gl):
        from ab.org.allbinary.graphics.opengles.OpenGLCapabilities import OpenGLCapabilities
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        try:
            if not (self.created):
                self.created = True
                PreLogUtil.put((_js if [_js for _js in (CommonLabels.getInstance().START_LABEL,)][0] is not None else "null") + (_js if [_js for _js in (unicode(OpenGLCapabilities.getInstance()),)][0] is not None else "null"), self, self.renderStrings.ON_SURFACE_CREATED)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.renderStrings.ON_SURFACE_CREATED, e)
    

    @java_hints(gl="GL10", loadTextures="LoadTextures")
    def onSurfaceCreated_j2(self, gl, loadTextures):
        from ab.org.allbinary.graphics.opengles.OpenGLLogUtil import OpenGLLogUtil
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.org.allbinary.device.LoadTextures import LoadTextures
        try:
            loadTextures.load(gl)
            OpenGLLogUtil.getInstance().logError(gl)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.renderStrings.ON_SURFACE_CREATED, e)

    def onSurfaceCreated(self, *args):
        implementation = OpenGLUtil.__dict__.get("onSurfaceCreated_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, OpenGLUtil)(*args)
        return super(OpenGLUtil, self).onSurfaceCreated(*args)
    

    # throws Exception
    @java_hints(gl="GL10", graphics="OpenGLESGraphics")
    def onSurfaceChanged(self, gl, graphics):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.org.allbinary.device.OpenGLESGraphics import OpenGLESGraphics
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.image.opengles.OpenGLImageCache import OpenGLImageCache
        from ab.org.allbinary.image.opengles.OpenGLImageCacheFactory import OpenGLImageCacheFactory
        if not (self.surfaceCreatedAndInitialized):
            graphics.init()
            self.surfaceCreatedAndInitialized = True
        graphics.update()
        progressCanvas = ProgressCanvasFactory.getInstance()
        progressCanvas.update(graphics)
        (OpenGLImageCacheFactory.getInstance()).update(gl)
        self.processRunnables()
        self.set(gl)
    

    @java_hints(image="Image")
    def addImage(self, image):
        from ab.javax.microedition.lcdui.Image import Image
        encapsulateImage = self.preResourceImageUtil.encapsulate(image)
        if encapsulateImage is not image:
            with java_monitor(self.anyType):
                self.list_.add(encapsulateImage)
            return encapsulateImage
        return image
    

    def clear(self):
        with java_monitor(self.anyType):
            self.list_.clear()
    

    @java_hints(runnable="object")
    def addRunnable(self, runnable):
        with java_monitor(self.lockObject):
            if not (self.runnableList.contains(runnable)):
                self.runnableList.add(runnable)
                self.displayInfoSingleton.add(self.canvasStrings.SCALED_IMAGES)
    

    def processRunnables(self):
        with java_monitor(self.lockObject):
            runnable = None
            size = self.runnableList.size()
            for index in range(0, size):
                runnable = self.runnableList.get(index)
                runnable.run()
            self.runnableList.clear()
    

    # throws Exception
    @java_hints(gl="GL10")
    def set(self, gl):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        size = self.list_.size()
        image = None
        for index2 in range(0, size):
            image = self.list_.get(index2)
            image.set(gl)
# from javax.microedition.khronos.opengles.GL10 import GL10
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.device.LoadTextures import LoadTextures
# from org.allbinary.device.OpenGLESGraphics import OpenGLESGraphics
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.opengles.renderer.RendererStrings import RendererStrings
# from org.allbinary.image.PreResourceImageUtil import PreResourceImageUtil
# from org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
# from org.allbinary.image.opengles.OpenGLImageCache import OpenGLImageCache
# from org.allbinary.image.opengles.OpenGLImageCacheFactory import OpenGLImageCacheFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.thread.SynchObject import SynchObject
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _OpenGLUtil_instance():
    return OpenGLUtil()

lazy_static(OpenGLUtil, "instance", _OpenGLUtil_instance)

