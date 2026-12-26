# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.opengles

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLLogUtil(object):
    instance = None

    def _init_fields(self):
        self.MAX_TEXTURE = " Max Texture Size: "
        self.LOG_ERROR = "logError"
        self.IMAGE = " Image: "

    def __init__(self):
        OpenGLLogUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return OpenGLLogUtil.instance
    

    @java_hints(gl="GL10")
    def logError_j1(self, gl):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.org.allbinary.image.opengles.OpenGLStrings import OpenGLStrings
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        error = gl.glGetError()
        if error != GL10.GL_NO_ERROR:
            stringBuffer = StringMaker()
            stringBuffer.append(OpenGLStrings.getInstance().GL_ERROR_LABEL)
            stringBuffer.appendint(error)
            if error == 1281:
                stringBuffer.append(self.MAX_TEXTURE)
                maxTextureSize = [0] * (1)
                gl.glGetIntegerv(GL10.GL_MAX_TEXTURE_SIZE, maxTextureSize, 0)
                stringBuffer.appendint(maxTextureSize[0])
            if error == 1280:
                PreLogUtil.put(unicode(stringBuffer), self, OpenGLStrings.getInstance().SET)
            else:
                ForcedLogUtil.log(unicode(stringBuffer), self)
    

    @java_hints(gl="GL10", image="Image")
    def logError_j2(self, gl, image):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.opengles.OpenGLStrings import OpenGLStrings
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        error = gl.glGetError()
        if error != GL10.GL_NO_ERROR:
            stringBuffer = StringMaker()
            stringBuffer.append(OpenGLStrings.getInstance().GL_ERROR_LABEL)
            stringBuffer.appendint(error)
            if error == 1281:
                stringBuffer.append(self.MAX_TEXTURE)
                maxTextureSize = [0] * (1)
                gl.glGetIntegerv(GL10.GL_MAX_TEXTURE_SIZE, maxTextureSize, 0)
                stringBuffer.appendint(maxTextureSize[0])
            stringBuffer.append(self.IMAGE)
            stringBuffer.append(unicode(image))
            PreLogUtil.put(unicode(stringBuffer), self, self.LOG_ERROR)

    def logError(self, *args):
        implementation = OpenGLLogUtil.__dict__.get("logError_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, OpenGLLogUtil)(*args)
        return super(OpenGLLogUtil, self).logError(*args)
# from javax.microedition.khronos.opengles.GL10 import GL10
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.image.opengles.OpenGLStrings import OpenGLStrings
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil


def _OpenGLLogUtil_instance():
    return OpenGLLogUtil()

lazy_static(OpenGLLogUtil, "instance", _OpenGLLogUtil_instance)

