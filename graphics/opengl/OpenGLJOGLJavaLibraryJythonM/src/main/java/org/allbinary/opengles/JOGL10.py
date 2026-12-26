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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.javax.microedition.khronos.opengles.GL10 import GL10


#JOGLEToKhronosGL10
class JOGL10(GL10):

    def _init_fields(self):
        self.RED = "red: "
        self.GREEN = " green: "
        self.BLUE = " blue: "
        self.ALPHA = " alpha: "
        self.PNAME = "pname: "
        self._PNAME = " pname: "
        self.PARAM = " param: "
        self.PARAMS = " params: "
        self.LIGHT = "light: "
        self.FACE = "face: "
        self.TARGET = "target: "
        if "gl10" not in vars(self): self.gl10 = None
        if "glu" not in vars(self): self.glu = None
        if "GL_LINE" not in vars(self): self.GL_LINE = 0
        if "GL_QUAD_STRIP" not in vars(self): self.GL_QUAD_STRIP = 0
    

    @java_hints(gl="GL", gl2="GL2")
    def __init__(self, gl, gl2):
        from ab.com.jogamp.opengl.glu.GLU import GLU
        from ab.com.jogamp.opengl.GL import GL
        from ab.com.jogamp.opengl.GL2 import GL2
        JOGL10._init_fields(self)
        self.gl10 = gl2
        self.glu = GLU.createGLU(self.gl10)
        self.GL_LINE = GL2.GL_LINE
        self.GL_QUAD_STRIP = GL2.GL_QUAD_STRIP
    

    def getJOGLGL(self):
        from ab.com.jogamp.opengl.GL2 import GL2
        return self.gl10
    

    @java_hints(texture="int")
    def glActiveTexture(self, texture):
        self.gl10.glActiveTexture(texture)
    

    @java_hints(func="int", ref="float")
    def glAlphaFunc(self, func, ref):
        self.gl10.glAlphaFunc(func, ref)
    

    @java_hints(target="int", texture="int")
    def glBindTexture(self, target, texture):
        self.gl10.glBindTexture(target, texture)
    

    @java_hints(sfactor="int", dfactor="int")
    def glBlendFunc(self, sfactor, dfactor):
        self.gl10.glBlendFunc(sfactor, dfactor)
    

    @java_hints(mask="int")
    def glClear(self, mask):
        self.gl10.glClear(mask)
    

    @java_hints(red="float", green="float", blue="float", alpha="float")
    def glClearColor(self, red, green, blue, alpha):
        self.gl10.glClearColor(red, green, blue, alpha)
    

    @java_hints(depth="float")
    def glClearDepthf(self, depth):
        self.gl10.glClearDepthf(depth)
    

    @java_hints(s="int")
    def glClearStencil(self, s):
        self.gl10.glClearStencil(s)
    

    @java_hints(texture="int")
    def glClientActiveTexture(self, texture):
        self.gl10.glClientActiveTexture(texture)
    

    @java_hints(red="float", green="float", blue="float", alpha="float")
    def glColor4f(self, red, green, blue, alpha):
        self.gl10.glColor4f(red, green, blue, alpha)
    

    @java_hints(red="bool", green="bool", blue="bool", alpha="bool")
    def glColorMask(self, red, green, blue, alpha):
        self.gl10.glColorMask(red, green, blue, alpha)
    

    @java_hints(size="int", type_="int", stride="int", pointer="Buffer")
    def glColorPointer(self, size, type_, stride, pointer):
        (getattr(self.gl10, "glColorPointer_j4_1", self.gl10.glColorPointer) if type(self.gl10).__name__ == "GL2" else self.gl10.glColorPointer)(size, type_, stride, pointer)
    

    @java_hints(target="int", level="int", internalformat="int", width="int", height="int", border="int", imageSize="int", data="Buffer")
    def glCompressedTexImage2D(self, target, level, internalformat, width, height, border, imageSize, data):
        (getattr(self.gl10, "glCompressedTexImage2D_j8_1", self.gl10.glCompressedTexImage2D) if type(self.gl10).__name__ == "GL2" else self.gl10.glCompressedTexImage2D)(target, level, internalformat, width, height, border, imageSize, data)
    

    @java_hints(target="int", level="int", xoffset="int", yoffset="int", width="int", height="int", format="int", imageSize="int", data="Buffer")
    def glCompressedTexSubImage2D(self, target, level, xoffset, yoffset, width, height, format, imageSize, data):
        (getattr(self.gl10, "glCompressedTexSubImage2D_j9_1", self.gl10.glCompressedTexSubImage2D) if type(self.gl10).__name__ == "GL2" else self.gl10.glCompressedTexSubImage2D)(target, level, xoffset, yoffset, width, height, format, imageSize, data)
    

    @java_hints(target="int", level="int", internalformat="int", x="int", y="int", width="int", height="int", border="int")
    def glCopyTexImage2D(self, target, level, internalformat, x, y, width, height, border):
        self.gl10.glCopyTexImage2D(target, level, internalformat, x, y, width, height, border)
    

    @java_hints(target="int", level="int", xoffset="int", yoffset="int", x="int", y="int", width="int", height="int")
    def glCopyTexSubImage2D(self, target, level, xoffset, yoffset, x, y, width, height):
        self.gl10.glCopyTexSubImage2D(target, level, xoffset, yoffset, x, y, width, height)
    

    @java_hints(mode="int")
    def glCullFace(self, mode):
        self.gl10.glCullFace(mode)
    

    @java_hints(n="int", textures="list[int]", offset="int")
    def glDeleteTextures_j3(self, n, textures, offset):
        self.gl10.glDeleteTextures(n, textures, offset)
    

    @java_hints(n="int", textures="IntBuffer")
    def glDeleteTextures_j2(self, n, textures):
        self.gl10.glDeleteTextures(n, textures)

    def glDeleteTextures(self, *args):
        implementation = JOGL10.__dict__.get("glDeleteTextures_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glDeleteTextures(*args)
    

    @java_hints(func="int")
    def glDepthFunc(self, func):
        self.gl10.glDepthFunc(func)
    

    @java_hints(flag="bool")
    def glDepthMask(self, flag):
        self.gl10.glDepthMask(flag)
    

    @java_hints(zNear="float", zFar="float")
    def glDepthRangef(self, zNear, zFar):
        self.gl10.glDepthRangef(zNear, zFar)
    

    @java_hints(cap="int")
    def glDisable(self, cap):
        self.gl10.glDisable(cap)
    

    @java_hints(array="int")
    def glDisableClientState(self, array):
        self.gl10.glDisableClientState(array)
    

    @java_hints(mode="int", first="int", count="int")
    def glDrawArrays(self, mode, first, count):
        self.gl10.glDrawArrays(mode, first, count)
    

    @java_hints(mode="int", count="int", type_="int", indices="Buffer")
    def glDrawElements(self, mode, count, type_, indices):
        getattr(self.gl10, "glDrawElements_jsig_int_int_int_Buffer", self.gl10.glDrawElements)(mode, count, type_, indices)
    

    @java_hints(cap="int")
    def glEnable(self, cap):
        self.gl10.glEnable(cap)
    

    @java_hints(array="int")
    def glEnableClientState(self, array):
        self.gl10.glEnableClientState(array)
    

    def glFinish(self):
        self.gl10.glFinish()
    

    def glFlush(self):
        self.gl10.glFlush()
    

    @java_hints(pname="int", param="float")
    def glFogf(self, pname, param):
        self.gl10.glFogf(pname, param)
    

    @java_hints(pname="int", params="list[float]", offset="int")
    def glFogfv_j3(self, pname, params, offset):
        self.gl10.glFogfv(pname, params, offset)
    

    @java_hints(pname="int", params="FloatBuffer")
    def glFogfv_j2(self, pname, params):
        self.gl10.glFogfv(pname, params)

    def glFogfv(self, *args):
        implementation = JOGL10.__dict__.get("glFogfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glFogfv(*args)
    

    @java_hints(mode="int")
    def glFrontFace(self, mode):
        self.gl10.glFrontFace(mode)
    

    @java_hints(left="float", right="float", bottom="float", top="float", zNear="float", zFar="float")
    def glFrustumf(self, left, right, bottom, top, zNear, zFar):
        self.gl10.glFrustumf(left, right, bottom, top, zNear, zFar)
    

    @java_hints(n="int", textures="list[int]", offset="int")
    def glGenTextures_j3(self, n, textures, offset):
        self.gl10.glGenTextures(n, textures, offset)
    

    @java_hints(n="int", textures="IntBuffer")
    def glGenTextures_j2(self, n, textures):
        self.gl10.glGenTextures(n, textures)

    def glGenTextures(self, *args):
        implementation = JOGL10.__dict__.get("glGenTextures_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glGenTextures(*args)
    

    def glGetError(self):
        return self.gl10.glGetError()
    

    @java_hints(pname="int", params="list[int]", offset="int")
    def glGetIntegerv_j3(self, pname, params, offset):
        self.gl10.glGetIntegerv(pname, params, offset)
    

    @java_hints(pname="int", params="IntBuffer")
    def glGetIntegerv_j2(self, pname, params):
        self.gl10.glGetIntegerv(pname, params)

    def glGetIntegerv(self, *args):
        implementation = JOGL10.__dict__.get("glGetIntegerv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glGetIntegerv(*args)
    

    @java_hints(name="int")
    def glGetString(self, name):
        return self.gl10.glGetString(name)
    

    @java_hints(target="int", mode="int")
    def glHint(self, target, mode):
        self.gl10.glHint(target, mode)
    

    @java_hints(pname="int", param="float")
    def glLightModelf(self, pname, param):
        self.gl10.glLightModelf(pname, param)
    

    @java_hints(pname="int", params="list[float]", offset="int")
    def glLightModelfv_j3(self, pname, params, offset):
        self.gl10.glLightModelfv(pname, params, offset)
    

    @java_hints(pname="int", params="FloatBuffer")
    def glLightModelfv_j2(self, pname, params):
        self.gl10.glLightModelfv(pname, params)

    def glLightModelfv(self, *args):
        implementation = JOGL10.__dict__.get("glLightModelfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glLightModelfv(*args)
    

    @java_hints(light="int", pname="int", param="float")
    def glLightf(self, light, pname, param):
        self.gl10.glLightf(light, pname, param)
    

    @java_hints(light="int", pname="int", params="list[float]", offset="int")
    def glLightfv_j4(self, light, pname, params, offset):
        self.gl10.glLightfv(light, pname, params, offset)
    

    @java_hints(light="int", pname="int", params="FloatBuffer")
    def glLightfv_j3(self, light, pname, params):
        self.gl10.glLightfv(light, pname, params)

    def glLightfv(self, *args):
        implementation = JOGL10.__dict__.get("glLightfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glLightfv(*args)
    

    @java_hints(width="float")
    def glLineWidth(self, width):
        self.gl10.glLineWidth(width)
    

    def glLoadIdentity(self):
        self.gl10.glLoadIdentity()
    

    @java_hints(m="list[float]", offset="int")
    def glLoadMatrixf_j2(self, m, offset):
        self.gl10.glLoadMatrixf(m, offset)
    

    @java_hints(m="FloatBuffer")
    def glLoadMatrixf_j1(self, m):
        self.gl10.glLoadMatrixf(m)

    def glLoadMatrixf(self, *args):
        implementation = JOGL10.__dict__.get("glLoadMatrixf_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glLoadMatrixf(*args)
    

    @java_hints(opcode="int")
    def glLogicOp(self, opcode):
        self.gl10.glLogicOp(opcode)
    

    @java_hints(face="int", pname="int", param="float")
    def glMaterialf(self, face, pname, param):
        self.gl10.glMaterialf(face, pname, param)
    

    @java_hints(face="int", pname="int", params="list[float]", offset="int")
    def glMaterialfv_j4(self, face, pname, params, offset):
        self.gl10.glMaterialfv(face, pname, params, offset)
    

    @java_hints(face="int", pname="int", params="FloatBuffer")
    def glMaterialfv_j3(self, face, pname, params):
        self.gl10.glMaterialfv(face, pname, params)

    def glMaterialfv(self, *args):
        implementation = JOGL10.__dict__.get("glMaterialfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glMaterialfv(*args)
    

    @java_hints(mode="int")
    def glMatrixMode(self, mode):
        self.gl10.glMatrixMode(mode)
    

    @java_hints(m="list[float]", offset="int")
    def glMultMatrixf_j2(self, m, offset):
        self.gl10.glMultMatrixf(m, offset)
    

    @java_hints(m="FloatBuffer")
    def glMultMatrixf_j1(self, m):
        self.gl10.glMultMatrixf(m)

    def glMultMatrixf(self, *args):
        implementation = JOGL10.__dict__.get("glMultMatrixf_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glMultMatrixf(*args)
    

    @java_hints(target="int", s="float", t="float", r="float", q="float")
    def glMultiTexCoord4f(self, target, s, t, r, q):
        self.gl10.glMultiTexCoord4f(target, s, t, r, q)
    

    @java_hints(nx="float", ny="float", nz="float")
    def glNormal3f(self, nx, ny, nz):
        self.gl10.glNormal3f(nx, ny, nz)
    

    @java_hints(type_="int", stride="int", pointer="Buffer")
    def glNormalPointer(self, type_, stride, pointer):
        (getattr(self.gl10, "glNormalPointer_j3_1", self.gl10.glNormalPointer) if type(self.gl10).__name__ == "GL2" else self.gl10.glNormalPointer)(type_, stride, pointer)
    

    @java_hints(left="float", right="float", bottom="float", top="float", zNear="float", zFar="float")
    def glOrthof(self, left, right, bottom, top, zNear, zFar):
        self.gl10.glOrthof(left, right, bottom, top, zNear, zFar)
    

    @java_hints(pname="int", param="int")
    def glPixelStorei(self, pname, param):
        self.gl10.glPixelStorei(pname, param)
    

    @java_hints(size="float")
    def glPointSize(self, size):
        self.gl10.glPointSize(size)
    

    @java_hints(factor="float", units="float")
    def glPolygonOffset(self, factor, units):
        self.gl10.glPolygonOffset(factor, units)
    

    def glPopMatrix(self):
        self.gl10.glPopMatrix()
    

    def glPushMatrix(self):
        self.gl10.glPushMatrix()
    

    @java_hints(x="int", y="int", width="int", height="int", format="int", type_="int", pixels="Buffer")
    def glReadPixels(self, x, y, width, height, format, type_, pixels):
        (getattr(self.gl10, "glReadPixels_j7_1", self.gl10.glReadPixels) if type(self.gl10).__name__ == "GL2" else self.gl10.glReadPixels)(x, y, width, height, format, type_, pixels)
    

    @java_hints(angle="float", x="float", y="float", z="float")
    def glRotatef(self, angle, x, y, z):
        self.gl10.glRotatef(angle, x, y, z)
    

    @java_hints(angle="int", x="int", y="int", z="int")
    def glRotatex(self, angle, x, y, z):
        self.gl10.glRotatef(float(angle), float(x), float(y), float(z))
    

    @java_hints(value="float", invert="bool")
    def glSampleCoverage(self, value, invert):
        self.gl10.glSampleCoverage(value, invert)
    

    @java_hints(x="float", y="float", z="float")
    def glScalef(self, x, y, z):
        self.gl10.glScalef(x, y, z)
    

    @java_hints(x="int", y="int", z="int")
    def glScalex(self, x, y, z):
        self.gl10.glScalef(float(x), float(y), float(z))
    

    @java_hints(x="int", y="int", width="int", height="int")
    def glScissor(self, x, y, width, height):
        self.gl10.glScissor(x, y, width, height)
    

    @java_hints(mode="int")
    def glShadeModel(self, mode):
        self.gl10.glShadeModel(mode)
    

    @java_hints(func="int", ref="int", mask="int")
    def glStencilFunc(self, func, ref, mask):
        self.gl10.glStencilFunc(func, ref, mask)
    

    @java_hints(mask="int")
    def glStencilMask(self, mask):
        self.gl10.glStencilMask(mask)
    

    @java_hints(fail="int", zfail="int", zpass="int")
    def glStencilOp(self, fail, zfail, zpass):
        self.gl10.glStencilOp(fail, zfail, zpass)
    

    @java_hints(size="int", type_="int", stride="int", pointer="Buffer")
    def glTexCoordPointer(self, size, type_, stride, pointer):
        (getattr(self.gl10, "glTexCoordPointer_j4_1", self.gl10.glTexCoordPointer) if type(self.gl10).__name__ == "GL2" else self.gl10.glTexCoordPointer)(size, type_, stride, pointer)
    

    @java_hints(target="int", pname="int", param="float")
    def glTexEnvf(self, target, pname, param):
        self.gl10.glTexEnvf(target, pname, param)
    

    @java_hints(target="int", pname="int", params="list[float]", offset="int")
    def glTexEnvfv_j4(self, target, pname, params, offset):
        self.gl10.glTexEnvfv(target, pname, params, offset)
    

    @java_hints(target="int", pname="int", params="FloatBuffer")
    def glTexEnvfv_j3(self, target, pname, params):
        self.gl10.glTexEnvfv(target, pname, params)

    def glTexEnvfv(self, *args):
        implementation = JOGL10.__dict__.get("glTexEnvfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glTexEnvfv(*args)
    

    @java_hints(target="int", level="int", internalformat="int", width="int", height="int", border="int", format="int", type_="int", pixels="Buffer")
    def glTexImage2D(self, target, level, internalformat, width, height, border, format, type_, pixels):
        (getattr(self.gl10, "glTexImage2D_j9_1", self.gl10.glTexImage2D) if type(self.gl10).__name__ == "GL2" else self.gl10.glTexImage2D)(target, level, internalformat, width, height, border, format, type_, pixels)
    

    @java_hints(target="int", pname="int", param="float")
    def glTexParameterf(self, target, pname, param):
        self.gl10.glTexParameterf(target, pname, param)
    

    @java_hints(target="int", pname="int", param="int")
    def glTexParameteri(self, target, pname, param):
        self.gl10.glTexParameteri(target, pname, param)
    

    @java_hints(target="int", level="int", xoffset="int", yoffset="int", width="int", height="int", format="int", type_="int", pixels="Buffer")
    def glTexSubImage2D(self, target, level, xoffset, yoffset, width, height, format, type_, pixels):
        (getattr(self.gl10, "glTexSubImage2D_j9_1", self.gl10.glTexSubImage2D) if type(self.gl10).__name__ == "GL2" else self.gl10.glTexSubImage2D)(target, level, xoffset, yoffset, width, height, format, type_, pixels)
    

    @java_hints(x="float", y="float", z="float")
    def glTranslatef(self, x, y, z):
        self.gl10.glTranslatef(x, y, z)
    

    @java_hints(size="int", type_="int", stride="int", pointer="Buffer")
    def glVertexPointer(self, size, type_, stride, pointer):
        (getattr(self.gl10, "glVertexPointer_j4_1", self.gl10.glVertexPointer) if type(self.gl10).__name__ == "GL2" else self.gl10.glVertexPointer)(size, type_, stride, pointer)
    

    @java_hints(x="int", y="int", width="int", height="int")
    def glViewport(self, x, y, width, height):
        self.gl10.glViewport(x, y, width, height)
    

    @java_hints(i="int")
    def glBegin(self, i):
        self.gl10.glBegin(i)
    

    def glEnd(self):
        self.gl10.glEnd()
    

    @java_hints(f="float", f2="float", f3="float")
    def glVertex3f(self, f, f2, f3):
        self.gl10.glVertex3f(f, f2, f3)
    

    @java_hints(i="int", i1="int")
    def glPolygonMode(self, i, i1):
        self.gl10.glPolygonMode(i, i1)
# from com.jogamp.opengl.glu.GLU import GLU
# from com.jogamp.opengl.GL import GL
# from com.jogamp.opengl.GL2 import GL2
# from java.nio.Buffer import Buffer
# from java.nio.FloatBuffer import FloatBuffer
# from java.nio.IntBuffer import IntBuffer


