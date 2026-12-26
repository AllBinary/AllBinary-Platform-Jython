# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.opengles.shader

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class OpenGLObject3dProcessor(object):

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()

    def __init__(self):
        OpenGLObject3dProcessor._init_fields(self)
    

    @java_hints(gl="GL10", object3d="object")
    def process_j2(self, gl, object3d):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        pass
    

    @java_hints(gl="GL10", object3d="object", index="int")
    def process_j3(self, gl, object3d, index):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        pass

    def process(self, *args):
        implementation = OpenGLObject3dProcessor.__dict__.get("process_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, OpenGLObject3dProcessor)(*args)
        return super(OpenGLObject3dProcessor, self).process(*args)
# from javax.microedition.khronos.opengles.GL10 import GL10
# from org.allbinary.string.CommonStrings import CommonStrings


