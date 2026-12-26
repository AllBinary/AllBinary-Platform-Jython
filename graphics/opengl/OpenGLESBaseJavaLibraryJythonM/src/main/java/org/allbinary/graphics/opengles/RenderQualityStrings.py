# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.opengles

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class RenderQualityStrings(object):
    INSTANCE = None

    def _init_fields(self):
        self.JOGL = "JOGL"
        self.DETAIL = "detail"
        self.CAMERA_BACK = "cameraBack"
        self.CAR_GLOW = "carGlow"
        self.SAMPLER = "myTexture"
        self.LIGHT_POSITION = "lightPos"
        self.LIGHT_COLOR = "lightColor"
        self.CAMERA_POSITION = "cameraPos"
        self.DIMENSION_SEPARATOR = "x"
        self.BEGIN_METHOD = "begin"
        self.LINKED_PROGRAM = " linked=true program="
        self.SHADER_LABEL = " shader="
        self.CREATE_METHOD = "create"
        self.LINK_FAILURE = "Failed to link "
        self.ES3_REQUIRED = "Expected an ES 3 context, got major version "
        self.LEGACY_CACHED = " quality=Legacy cached=true"
        self.AUTOMATIC_METHOD = "automatic"
    

    def __init__(self):
        RenderQualityStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return RenderQualityStrings.INSTANCE


def _RenderQualityStrings_INSTANCE():
    return RenderQualityStrings()

lazy_static(RenderQualityStrings, "INSTANCE", _RenderQualityStrings_INSTANCE)

