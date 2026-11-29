# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.device

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.javax.microedition.lcdui.Graphics import Graphics
from ab.org.allbinary.image.opengles.OpenGLSurfaceChangedInterface import OpenGLSurfaceChangedInterface
from ab.org.allbinary.device.GraphicsInterface import GraphicsInterface


@java_inherited_overloads
class OpenGLESGraphics(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Graphics, OpenGLSurfaceChangedInterface, GraphicsInterface))
    def _java_defaults(self):
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("gl", None)

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
        self.gl = NullGL10.NULL_GL10
    

    def __init__(self):
        OpenGLESGraphics._java_defaults(self)
        super(OpenGLESGraphics, self).__init__()
        OpenGLESGraphics._init_fields(self)
    

    def updateGL(self, gl):
        from ab.javax.microedition.khronos.opengles.GL import GL
        pass
    

    def set(self, gl):
        from ab.javax.microedition.khronos.opengles.GL import GL
        pass
    

    # throws Exception
    def init(self):
        pass
    

    # throws Exception
    def update(self):
        pass
    

    def setOrthoginalMode(self):
        pass
    

    def setCameraMode(self):
        pass
    

    def getGl10(self):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        return self.gl
    

    def setFontDebug(self, font, fontDebug):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.org.allbinary.graphics.font.FontDebugBase import FontDebugBase
        raise RuntimeError()
# from javax.microedition.khronos.opengles.GL import GL
# from javax.microedition.khronos.opengles.GL10 import GL10
# from javax.microedition.lcdui.Font import Font
# from org.allbinary.graphics.font.FontDebugBase import FontDebugBase
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.device.NullGL10 import NullGL10


