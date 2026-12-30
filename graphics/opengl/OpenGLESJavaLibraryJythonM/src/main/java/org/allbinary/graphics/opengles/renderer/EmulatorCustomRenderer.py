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
# package org.allbinary.graphics.opengles.renderer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import time
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading


class EmulatorCustomRenderer(object):

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.renderStrings = RendererStrings.getInstance()

    def __init__(self):
        EmulatorCustomRenderer._init_fields(self)
    

    @java_hints(gl="GL10", eglConfig="EGLConfig")
    def onSurfaceCreated(self, gl, eglConfig):
        from ab.javax.microedition.khronos.egl.EGLConfig import EGLConfig
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.org.allbinary.emulator.InitEmulatorFactory import InitEmulatorFactory
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        self.logUtil.putF(self.commonStrings.START, self, self.renderStrings.ON_SURFACE_CREATED)
        initEmulatorFactory = InitEmulatorFactory.getInstance()
        if not (java_predicate(initEmulatorFactory, "isInitEmulator")):
            try:
                WAIT_FOR_EMULATOR = "Waiting on Emulator Initialization"
                while not (java_predicate(initEmulatorFactory, "isInitEmulator")):
                    PreLogUtil.put(WAIT_FOR_EMULATOR, self, self.renderStrings.ON_SURFACE_CREATED)
                    time.sleep((180) / 1000)
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.renderStrings.ON_SURFACE_CREATED, e)
# from javax.microedition.khronos.egl.EGLConfig import EGLConfig
# from javax.microedition.khronos.opengles.GL10 import GL10
# from org.allbinary.emulator.InitEmulatorFactory import InitEmulatorFactory
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
from ab.org.allbinary.graphics.opengles.renderer.RendererStrings import RendererStrings


