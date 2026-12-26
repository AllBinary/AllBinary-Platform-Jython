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
# package org.allbinary.opengles

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.javax.microedition.khronos.opengles.GL11 import GL11
from ab.org.allbinary.opengles.JOGL10 import JOGL10


#JOGLEToKhronosGL11
@java_inherited_overloads
class JOGL11(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(JOGL10, GL11))
    def _java_defaults(self):
        vars(self).setdefault("gl11", None)

    def _init_fields(self):
        if "gl11" not in vars(self): self.gl11 = None

    def __init__(self, *args):
        if len(args) == 1:
            JOGL11._constructor1(self, *args)
        elif len(args) == 2:
            JOGL11._constructor2(self, *args)
    

    @java_hints(gl="GL")
    def _constructor1(self, gl):
        JOGL11._java_defaults(self)
        from ab.com.jogamp.opengl.GL import GL
        from ab.com.jogamp.opengl.GL2 import GL2
        JOGL11._constructor2(self, gl, gl)
    

    @java_hints(gl="GL", gl2="GL2")
    def _constructor2(self, gl, gl2):
        JOGL11._java_defaults(self)
        from ab.com.jogamp.opengl.GL import GL
        from ab.com.jogamp.opengl.GL2 import GL2
        super(JOGL11, self).__init__(gl, gl2)
        JOGL11._init_fields(self)
        self.gl11 = self.getJOGLGL()
    

    @java_hints(target="int", buffer="int")
    def glBindBuffer(self, target, buffer):
        self.gl11.glBindBuffer(target, buffer)
    

    @java_hints(target="int", size="int", data="Buffer", usage="int")
    def glBufferData(self, target, size, data, usage):
        self.gl11.glBufferData(target, size, data, usage)
    

    @java_hints(target="int", offset="int", size="int", data="Buffer")
    def glBufferSubData(self, target, offset, size, data):
        self.gl11.glBufferSubData(target, offset, size, data)
    

    @java_hints(plane="int", equation="list[float]", offset="int")
    def glClipPlanef_j3(self, plane, equation, offset):
        self.gl11.glClipPlanef(plane, equation, offset)
    

    @java_hints(plane="int", equation="FloatBuffer")
    def glClipPlanef_j2(self, plane, equation):
        self.gl11.glClipPlanef(plane, equation)

    def glClipPlanef(self, *args):
        implementation = JOGL11.__dict__.get("glClipPlanef_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL11)(*args)
        return super(JOGL11, self).glClipPlanef(*args)
    

    @java_hints(red="int", green="int", blue="int", alpha="int")
    def glColor4ub(self, red, green, blue, alpha):
        self.gl11.glColor4ub(red, green, blue, alpha)
    

    @java_hints(size="int", type_="int", stride="int", offset="int")
    def glColorPointer(self, size, type_, stride, offset):
        (getattr(self.gl11, "glColorPointer_j4_2", self.gl11.glColorPointer) if type(self.gl11).__name__ == "GL2" else self.gl11.glColorPointer)(size, type_, stride, offset)
    

    @java_hints(n="int", buffers="list[int]", offset="int")
    def glDeleteBuffers_j3(self, n, buffers, offset):
        self.gl11.glDeleteBuffers(n, buffers, offset)
    

    @java_hints(n="int", buffers="IntBuffer")
    def glDeleteBuffers_j2(self, n, buffers):
        self.gl11.glDeleteBuffers(n, buffers)

    def glDeleteBuffers(self, *args):
        implementation = JOGL11.__dict__.get("glDeleteBuffers_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL11)(*args)
        return super(JOGL11, self).glDeleteBuffers(*args)
    

    @java_hints(mode="int", count="int", type_="int", offset="int")
    def glDrawElements(self, mode, count, type_, offset):
        getattr(self.gl11, "glDrawElements_jsig_int_int_int_long", self.gl11.glDrawElements)(mode, count, type_, offset)
    

    @java_hints(n="int", buffers="list[int]", offset="int")
    def glGenBuffers_j3(self, n, buffers, offset):
        self.gl11.glGenBuffers(n, buffers, offset)
    

    @java_hints(n="int", buffers="IntBuffer")
    def glGenBuffers_j2(self, n, buffers):
        self.gl11.glGenBuffers(n, buffers)

    def glGenBuffers(self, *args):
        implementation = JOGL11.__dict__.get("glGenBuffers_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL11)(*args)
        return super(JOGL11, self).glGenBuffers(*args)
    

    @java_hints(target="int", pname="int", params="list[int]", offset="int")
    def glGetBufferParameteriv_j4(self, target, pname, params, offset):
        self.gl11.glGetBufferParameteriv(target, pname, params, offset)
    

    @java_hints(target="int", pname="int", params="IntBuffer")
    def glGetBufferParameteriv_j3(self, target, pname, params):
        self.gl11.glGetBufferParameteriv(target, pname, params)

    def glGetBufferParameteriv(self, *args):
        implementation = JOGL11.__dict__.get("glGetBufferParameteriv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL11)(*args)
        return super(JOGL11, self).glGetBufferParameteriv(*args)
    

    @java_hints(pname="int", eqn="list[float]", offset="int")
    def glGetClipPlanef_j3(self, pname, eqn, offset):
        self.gl11.glGetClipPlanef(pname, eqn, offset)
    

    @java_hints(pname="int", eqn="FloatBuffer")
    def glGetClipPlanef_j2(self, pname, eqn):
        self.gl11.glGetClipPlanef(pname, eqn)

    def glGetClipPlanef(self, *args):
        implementation = JOGL11.__dict__.get("glGetClipPlanef_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL11)(*args)
        return super(JOGL11, self).glGetClipPlanef(*args)
    

    @java_hints(pname="int", params="list[float]", offset="int")
    def glGetFloatv_j3(self, pname, params, offset):
        self.gl11.glGetFloatv(pname, params, offset)
    

    @java_hints(pname="int", params="FloatBuffer")
    def glGetFloatv_j2(self, pname, params):
        self.gl11.glGetFloatv(pname, params)

    def glGetFloatv(self, *args):
        implementation = JOGL11.__dict__.get("glGetFloatv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL11)(*args)
        return super(JOGL11, self).glGetFloatv(*args)
    

    @java_hints(light="int", pname="int", params="list[float]", offset="int")
    def glGetLightfv_j4(self, light, pname, params, offset):
        self.gl11.glGetLightfv(light, pname, params, offset)
    

    @java_hints(light="int", pname="int", params="FloatBuffer")
    def glGetLightfv_j3(self, light, pname, params):
        self.gl11.glGetLightfv(light, pname, params)

    def glGetLightfv(self, *args):
        implementation = JOGL11.__dict__.get("glGetLightfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL11)(*args)
        return super(JOGL11, self).glGetLightfv(*args)
    

    @java_hints(face="int", pname="int", params="list[float]", offset="int")
    def glGetMaterialfv_j4(self, face, pname, params, offset):
        self.gl11.glGetMaterialfv(face, pname, params, offset)
    

    @java_hints(face="int", pname="int", params="FloatBuffer")
    def glGetMaterialfv_j3(self, face, pname, params):
        self.gl11.glGetMaterialfv(face, pname, params)

    def glGetMaterialfv(self, *args):
        implementation = JOGL11.__dict__.get("glGetMaterialfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL11)(*args)
        return super(JOGL11, self).glGetMaterialfv(*args)
    

    @java_hints(env="int", pname="int", params="list[int]", offset="int")
    def glGetTexEnviv_j4(self, env, pname, params, offset):
        self.gl11.glGetTexEnviv(env, pname, params, offset)
    

    @java_hints(env="int", pname="int", params="IntBuffer")
    def glGetTexEnviv_j3(self, env, pname, params):
        self.gl11.glGetTexEnviv(env, pname, params)

    def glGetTexEnviv(self, *args):
        implementation = JOGL11.__dict__.get("glGetTexEnviv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL11)(*args)
        return super(JOGL11, self).glGetTexEnviv(*args)
    

    @java_hints(target="int", pname="int", params="list[float]", offset="int")
    def glGetTexParameterfv_j4(self, target, pname, params, offset):
        self.gl11.glGetTexParameterfv(target, pname, params, offset)
    

    @java_hints(target="int", pname="int", params="FloatBuffer")
    def glGetTexParameterfv_j3(self, target, pname, params):
        self.gl11.glGetTexParameterfv(target, pname, params)

    def glGetTexParameterfv(self, *args):
        implementation = JOGL11.__dict__.get("glGetTexParameterfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL11)(*args)
        return super(JOGL11, self).glGetTexParameterfv(*args)
    

    @java_hints(target="int", pname="int", params="list[int]", offset="int")
    def glGetTexParameteriv_j4(self, target, pname, params, offset):
        self.gl11.glGetTexParameteriv(target, pname, params, offset)
    

    @java_hints(target="int", pname="int", params="IntBuffer")
    def glGetTexParameteriv_j3(self, target, pname, params):
        self.gl11.glGetTexParameteriv(target, pname, params)

    def glGetTexParameteriv(self, *args):
        implementation = JOGL11.__dict__.get("glGetTexParameteriv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL11)(*args)
        return super(JOGL11, self).glGetTexParameteriv(*args)
    

    @java_hints(buffer="int")
    def glIsBuffer(self, buffer):
        return self.gl11.glIsBuffer(buffer)
    

    @java_hints(cap="int")
    def glIsEnabled(self, cap):
        return self.gl11.glIsEnabled(cap)
    

    @java_hints(texture="int")
    def glIsTexture(self, texture):
        return self.gl11.glIsTexture(texture)
    

    @java_hints(type_="int", stride="int", offset="int")
    def glNormalPointer(self, type_, stride, offset):
        (getattr(self.gl11, "glNormalPointer_j3_2", self.gl11.glNormalPointer) if type(self.gl11).__name__ == "GL2" else self.gl11.glNormalPointer)(type_, stride, offset)
    

    @java_hints(pname="int", param="float")
    def glPointParameterf(self, pname, param):
        self.gl11.glPointParameterf(pname, param)
    

    @java_hints(pname="int", params="list[float]", offset="int")
    def glPointParameterfv_j3(self, pname, params, offset):
        self.gl11.glPointParameterfv(pname, params, offset)
    

    @java_hints(pname="int", params="FloatBuffer")
    def glPointParameterfv_j2(self, pname, params):
        self.gl11.glPointParameterfv(pname, params)

    def glPointParameterfv(self, *args):
        implementation = JOGL11.__dict__.get("glPointParameterfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL11)(*args)
        return super(JOGL11, self).glPointParameterfv(*args)
    

    @java_hints(size="int", type_="int", stride="int", offset="int")
    def glTexCoordPointer(self, size, type_, stride, offset):
        (getattr(self.gl11, "glTexCoordPointer_j4_2", self.gl11.glTexCoordPointer) if type(self.gl11).__name__ == "GL2" else self.gl11.glTexCoordPointer)(size, type_, stride, offset)
    

    @java_hints(target="int", pname="int", param="int")
    def glTexEnvi(self, target, pname, param):
        self.gl11.glTexEnvi(target, pname, param)
    

    @java_hints(target="int", pname="int", params="list[int]", offset="int")
    def glTexEnviv_j4(self, target, pname, params, offset):
        self.gl11.glTexEnviv(target, pname, params, offset)
    

    @java_hints(target="int", pname="int", params="IntBuffer")
    def glTexEnviv_j3(self, target, pname, params):
        self.gl11.glTexEnviv(target, pname, params)

    def glTexEnviv(self, *args):
        implementation = JOGL11.__dict__.get("glTexEnviv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL11)(*args)
        return super(JOGL11, self).glTexEnviv(*args)
    

    @java_hints(target="int", pname="int", params="list[float]", offset="int")
    def glTexParameterfv_j4(self, target, pname, params, offset):
        self.gl11.glTexParameterfv(target, pname, params, offset)
    

    @java_hints(target="int", pname="int", params="FloatBuffer")
    def glTexParameterfv_j3(self, target, pname, params):
        self.gl11.glTexParameterfv(target, pname, params)

    def glTexParameterfv(self, *args):
        implementation = JOGL11.__dict__.get("glTexParameterfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL11)(*args)
        return super(JOGL11, self).glTexParameterfv(*args)
    

    @java_hints(target="int", pname="int", param="int")
    def glTexParameteri(self, target, pname, param):
        self.gl11.glTexParameteri(target, pname, param)
    

    @java_hints(target="int", pname="int", params="list[int]", offset="int")
    def glTexParameteriv_j4(self, target, pname, params, offset):
        self.gl11.glTexParameteriv(target, pname, params, offset)
    

    @java_hints(target="int", pname="int", params="IntBuffer")
    def glTexParameteriv_j3(self, target, pname, params):
        self.gl11.glTexParameteriv(target, pname, params)

    def glTexParameteriv(self, *args):
        implementation = JOGL11.__dict__.get("glTexParameteriv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL11)(*args)
        return super(JOGL11, self).glTexParameteriv(*args)
    

    @java_hints(target="int", pname="int", params="list[int]", offset="int")
    def glTexParameterxv(self, target, pname, params, offset):
        self.gl11.glTexParameteriv(target, pname, params, offset)
    

    @java_hints(size="int", type_="int", stride="int", offset="int")
    def glVertexPointer(self, size, type_, stride, offset):
        (getattr(self.gl11, "glVertexPointer_j4_2", self.gl11.glVertexPointer) if type(self.gl11).__name__ == "GL2" else self.gl11.glVertexPointer)(size, type_, stride, offset)
# from com.jogamp.opengl.GL import GL
# from com.jogamp.opengl.GL2 import GL2
# from java.nio.Buffer import Buffer
# from java.nio.FloatBuffer import FloatBuffer
# from java.nio.IntBuffer import IntBuffer


