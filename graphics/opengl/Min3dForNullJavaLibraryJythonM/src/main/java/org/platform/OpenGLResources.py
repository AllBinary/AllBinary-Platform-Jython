# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.platform

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLResources(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return OpenGLResources.instance
    

    def init(self):
        pass
    

    @java_hints(name="str")
    def isExcluded(self, name):
        raise RuntimeError()
    

    @java_hints(name="str", defType="str", defPackage="str")
    def getIdentifier(self, name, defType, defPackage):
        raise RuntimeError()
    

    # throws Exception
    @java_hints(id="int")
    def openRawResource(self, id):
        from ab.java.io.InputStream import InputStream
        raise RuntimeError()
    

    # throws Exception
    @java_hints(resourceName="str")
    def openRawResourceFromName(self, resourceName):
        from ab.java.io.InputStream import InputStream
        raise RuntimeError()
    

    # throws Exception
    @java_hints(resourceName="str")
    def getResourceAsStream(self, resourceName):
        from ab.java.io.InputStream import InputStream
        raise RuntimeError()
    

    def getPackageName(self):
        raise RuntimeError()
# from java.io.InputStream import InputStream


def _OpenGLResources_instance():
    return OpenGLResources()

lazy_static(OpenGLResources, "instance", _OpenGLResources_instance)

