# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.opengles

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class NullOpenGLProcessorFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return NullOpenGLProcessorFactory.instance


def _NullOpenGLProcessorFactory_instance():
    from ab.org.allbinary.graphics.opengles.OpenGLProcessor import OpenGLProcessor
    return OpenGLProcessor()

lazy_static(NullOpenGLProcessorFactory, "instance", _NullOpenGLProcessorFactory_instance)

