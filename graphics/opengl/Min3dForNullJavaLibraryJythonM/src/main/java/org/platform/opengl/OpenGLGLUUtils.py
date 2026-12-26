# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.platform.opengl

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLGLUUtils(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return OpenGLGLUUtils.instance
    

    @java_hints(bmp="OpenGLBitmap", flip="bool")
    def makeByteBuffer(self, bmp, flip):
        from ab.org.allbinary.graphics.OpenGLBitmap import OpenGLBitmap
        raise RuntimeError()
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(gl="GL10", glVersion="str", target="int", level="int", generateMipMap="bool", openGLESImage="OpenGLESImage", border="int", flip="bool")
    def texImage2D_j8_1(self, gl, glVersion, target, level, generateMipMap, openGLESImage, border, flip):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        raise RuntimeError()
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(gl="GL10", glVersion="str", target="int", level="int", generateMipMap="bool", bitmap="OpenGLBitmap", border="int", flip="bool")
    def texImage2D_j8_2(self, gl, glVersion, target, level, generateMipMap, bitmap, border, flip):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.org.allbinary.graphics.OpenGLBitmap import OpenGLBitmap
        raise RuntimeError()

    def texImage2D(self, *args):
        if len(args) == 8 and True and (args[0] is None or any(base.__name__ == "GL10" for base in type(args[0]).__mro__)) and (args[1] is None or isinstance(args[1], basestring)) and isinstance(args[2], (int, long)) and not isinstance(args[2], bool) and isinstance(args[3], (int, long)) and not isinstance(args[3], bool) and isinstance(args[4], bool) and (args[5] is None or any(base.__name__ == "OpenGLESImage" for base in type(args[5]).__mro__)) and isinstance(args[6], (int, long)) and not isinstance(args[6], bool) and isinstance(args[7], bool):
            return OpenGLGLUUtils.__dict__["texImage2D_j8_1"].__get__(self, OpenGLGLUUtils)(*args)
        if len(args) == 8:
            return OpenGLGLUUtils.__dict__["texImage2D_j8_2"].__get__(self, OpenGLGLUUtils)(*args)
        implementation = OpenGLGLUUtils.__dict__.get("texImage2D_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, OpenGLGLUUtils)(*args)
        return super(OpenGLGLUUtils, self).texImage2D(*args)
# from java.nio.ByteBuffer import ByteBuffer
# from javax.microedition.khronos.opengles.GL10 import GL10
# from org.allbinary.graphics.OpenGLBitmap import OpenGLBitmap
# from org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage


def _OpenGLGLUUtils_instance():
    return OpenGLGLUUtils()

lazy_static(OpenGLGLUUtils, "instance", _OpenGLGLUUtils_instance)

