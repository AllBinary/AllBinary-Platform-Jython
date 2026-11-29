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
    

    def glActiveTexture(self, texture):
        self.gl10.glActiveTexture(texture)
    

    def glAlphaFunc(self, func, ref):
        self.gl10.glAlphaFunc(func, ref)
    

    def glBindTexture(self, target, texture):
        self.gl10.glBindTexture(target, texture)
    

    def glBlendFunc(self, sfactor, dfactor):
        self.gl10.glBlendFunc(sfactor, dfactor)
    

    def glClear(self, mask):
        self.gl10.glClear(mask)
    

    def glClearColor(self, red, green, blue, alpha):
        self.gl10.glClearColor(red, green, blue, alpha)
    

    def glClearDepthf(self, depth):
        self.gl10.glClearDepthf(depth)
    

    def glClearStencil(self, s):
        self.gl10.glClearStencil(s)
    

    def glClientActiveTexture(self, texture):
        self.gl10.glClientActiveTexture(texture)
    

    def glColor4f(self, red, green, blue, alpha):
        self.gl10.glColor4f(red, green, blue, alpha)
    

    def glColorMask(self, red, green, blue, alpha):
        self.gl10.glColorMask(red, green, blue, alpha)
    

    def glColorPointer(self, size, type_, stride, pointer):
        self.gl10.glColorPointer(size, type_, stride, pointer)
    

    def glCompressedTexImage2D(self, target, level, internalformat, width, height, border, imageSize, data):
        self.gl10.glCompressedTexImage2D(target, level, internalformat, width, height, border, imageSize, data)
    

    def glCompressedTexSubImage2D(self, target, level, xoffset, yoffset, width, height, format, imageSize, data):
        self.gl10.glCompressedTexSubImage2D(target, level, xoffset, yoffset, width, height, format, imageSize, data)
    

    def glCopyTexImage2D(self, target, level, internalformat, x, y, width, height, border):
        self.gl10.glCopyTexImage2D(target, level, internalformat, x, y, width, height, border)
    

    def glCopyTexSubImage2D(self, target, level, xoffset, yoffset, x, y, width, height):
        self.gl10.glCopyTexSubImage2D(target, level, xoffset, yoffset, x, y, width, height)
    

    def glCullFace(self, mode):
        self.gl10.glCullFace(mode)
    

    def glDeleteTextures_j3(self, n, textures, offset):
        self.gl10.glDeleteTextures(n, textures, offset)
    

    def glDeleteTextures_j2(self, n, textures):
        self.gl10.glDeleteTextures(n, textures)

    def glDeleteTextures(self, *args):
        implementation = JOGL10.__dict__.get("glDeleteTextures_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glDeleteTextures(*args)
    

    def glDepthFunc(self, func):
        self.gl10.glDepthFunc(func)
    

    def glDepthMask(self, flag):
        self.gl10.glDepthMask(flag)
    

    def glDepthRangef(self, zNear, zFar):
        self.gl10.glDepthRangef(zNear, zFar)
    

    def glDisable(self, cap):
        self.gl10.glDisable(cap)
    

    def glDisableClientState(self, array):
        self.gl10.glDisableClientState(array)
    

    def glDrawArrays(self, mode, first, count):
        self.gl10.glDrawArrays(mode, first, count)
    

    def glDrawElements(self, mode, count, type_, indices):
        self.gl10.glDrawElements(mode, count, type_, indices)
    

    def glEnable(self, cap):
        self.gl10.glEnable(cap)
    

    def glEnableClientState(self, array):
        self.gl10.glEnableClientState(array)
    

    def glFinish(self):
        self.gl10.glFinish()
    

    def glFlush(self):
        self.gl10.glFlush()
    

    def glFogf(self, pname, param):
        self.gl10.glFogf(pname, param)
    

    def glFogfv_j3(self, pname, params, offset):
        self.gl10.glFogfv(pname, params, offset)
    

    def glFogfv_j2(self, pname, params):
        self.gl10.glFogfv(pname, params)

    def glFogfv(self, *args):
        implementation = JOGL10.__dict__.get("glFogfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glFogfv(*args)
    

    def glFrontFace(self, mode):
        self.gl10.glFrontFace(mode)
    

    def glFrustumf(self, left, right, bottom, top, zNear, zFar):
        self.gl10.glFrustumf(left, right, bottom, top, zNear, zFar)
    

    def glGenTextures_j3(self, n, textures, offset):
        self.gl10.glGenTextures(n, textures, offset)
    

    def glGenTextures_j2(self, n, textures):
        self.gl10.glGenTextures(n, textures)

    def glGenTextures(self, *args):
        implementation = JOGL10.__dict__.get("glGenTextures_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glGenTextures(*args)
    

    def glGetError(self):
        return self.gl10.glGetError()
    

    def glGetIntegerv_j3(self, pname, params, offset):
        self.gl10.glGetIntegerv(pname, params, offset)
    

    def glGetIntegerv_j2(self, pname, params):
        self.gl10.glGetIntegerv(pname, params)

    def glGetIntegerv(self, *args):
        implementation = JOGL10.__dict__.get("glGetIntegerv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glGetIntegerv(*args)
    

    def glGetString(self, name):
        return self.gl10.glGetString(name)
    

    def glHint(self, target, mode):
        self.gl10.glHint(target, mode)
    

    def glLightModelf(self, pname, param):
        self.gl10.glLightModelf(pname, param)
    

    def glLightModelfv_j3(self, pname, params, offset):
        self.gl10.glLightModelfv(pname, params, offset)
    

    def glLightModelfv_j2(self, pname, params):
        self.gl10.glLightModelfv(pname, params)

    def glLightModelfv(self, *args):
        implementation = JOGL10.__dict__.get("glLightModelfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glLightModelfv(*args)
    

    def glLightf(self, light, pname, param):
        self.gl10.glLightf(light, pname, param)
    

    def glLightfv_j4(self, light, pname, params, offset):
        self.gl10.glLightfv(light, pname, params, offset)
    

    def glLightfv_j3(self, light, pname, params):
        self.gl10.glLightfv(light, pname, params)

    def glLightfv(self, *args):
        implementation = JOGL10.__dict__.get("glLightfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glLightfv(*args)
    

    def glLineWidth(self, width):
        self.gl10.glLineWidth(width)
    

    def glLoadIdentity(self):
        self.gl10.glLoadIdentity()
    

    def glLoadMatrixf_j2(self, m, offset):
        self.gl10.glLoadMatrixf(m, offset)
    

    def glLoadMatrixf_j1(self, m):
        self.gl10.glLoadMatrixf(m)

    def glLoadMatrixf(self, *args):
        implementation = JOGL10.__dict__.get("glLoadMatrixf_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glLoadMatrixf(*args)
    

    def glLogicOp(self, opcode):
        self.gl10.glLogicOp(opcode)
    

    def glMaterialf(self, face, pname, param):
        self.gl10.glMaterialf(face, pname, param)
    

    def glMaterialfv_j4(self, face, pname, params, offset):
        self.gl10.glMaterialfv(face, pname, params, offset)
    

    def glMaterialfv_j3(self, face, pname, params):
        self.gl10.glMaterialfv(face, pname, params)

    def glMaterialfv(self, *args):
        implementation = JOGL10.__dict__.get("glMaterialfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glMaterialfv(*args)
    

    def glMatrixMode(self, mode):
        self.gl10.glMatrixMode(mode)
    

    def glMultMatrixf_j2(self, m, offset):
        self.gl10.glMultMatrixf(m, offset)
    

    def glMultMatrixf_j1(self, m):
        self.gl10.glMultMatrixf(m)

    def glMultMatrixf(self, *args):
        implementation = JOGL10.__dict__.get("glMultMatrixf_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glMultMatrixf(*args)
    

    def glMultiTexCoord4f(self, target, s, t, r, q):
        self.gl10.glMultiTexCoord4f(target, s, t, r, q)
    

    def glNormal3f(self, nx, ny, nz):
        self.gl10.glNormal3f(nx, ny, nz)
    

    def glNormalPointer(self, type_, stride, pointer):
        self.gl10.glNormalPointer(type_, stride, pointer)
    

    def glOrthof(self, left, right, bottom, top, zNear, zFar):
        self.gl10.glOrthof(left, right, bottom, top, zNear, zFar)
    

    def glPixelStorei(self, pname, param):
        self.gl10.glPixelStorei(pname, param)
    

    def glPointSize(self, size):
        self.gl10.glPointSize(size)
    

    def glPolygonOffset(self, factor, units):
        self.gl10.glPolygonOffset(factor, units)
    

    def glPopMatrix(self):
        self.gl10.glPopMatrix()
    

    def glPushMatrix(self):
        self.gl10.glPushMatrix()
    

    def glReadPixels(self, x, y, width, height, format, type_, pixels):
        self.gl10.glReadPixels(x, y, width, height, format, type_, pixels)
    

    def glRotatef(self, angle, x, y, z):
        self.gl10.glRotatef(angle, x, y, z)
    

    def glRotatex(self, angle, x, y, z):
        self.gl10.glRotatef(angle, x, y, z)
    

    def glSampleCoverage(self, value, invert):
        self.gl10.glSampleCoverage(value, invert)
    

    def glScalef(self, x, y, z):
        self.gl10.glScalef(x, y, z)
    

    def glScalex(self, x, y, z):
        self.gl10.glScalef(x, y, z)
    

    def glScissor(self, x, y, width, height):
        self.gl10.glScissor(x, y, width, height)
    

    def glShadeModel(self, mode):
        self.gl10.glShadeModel(mode)
    

    def glStencilFunc(self, func, ref, mask):
        self.gl10.glStencilFunc(func, ref, mask)
    

    def glStencilMask(self, mask):
        self.gl10.glStencilMask(mask)
    

    def glStencilOp(self, fail, zfail, zpass):
        self.gl10.glStencilOp(fail, zfail, zpass)
    

    def glTexCoordPointer(self, size, type_, stride, pointer):
        self.gl10.glTexCoordPointer(size, type_, stride, pointer)
    

    def glTexEnvf(self, target, pname, param):
        self.gl10.glTexEnvf(target, pname, param)
    

    def glTexEnvfv_j4(self, target, pname, params, offset):
        self.gl10.glTexEnvfv(target, pname, params, offset)
    

    def glTexEnvfv_j3(self, target, pname, params):
        self.gl10.glTexEnvfv(target, pname, params)

    def glTexEnvfv(self, *args):
        implementation = JOGL10.__dict__.get("glTexEnvfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, JOGL10)(*args)
        return super(JOGL10, self).glTexEnvfv(*args)
    

    def glTexImage2D(self, target, level, internalformat, width, height, border, format, type_, pixels):
        self.gl10.glTexImage2D(target, level, internalformat, width, height, border, format, type_, pixels)
    

    def glTexParameterf(self, target, pname, param):
        self.gl10.glTexParameterf(target, pname, param)
    

    def glTexParameteri(self, target, pname, param):
        self.gl10.glTexParameteri(target, pname, param)
    

    def glTexSubImage2D(self, target, level, xoffset, yoffset, width, height, format, type_, pixels):
        self.gl10.glTexSubImage2D(target, level, xoffset, yoffset, width, height, format, type_, pixels)
    

    def glTranslatef(self, x, y, z):
        self.gl10.glTranslatef(x, y, z)
    

    def glVertexPointer(self, size, type_, stride, pointer):
        self.gl10.glVertexPointer(size, type_, stride, pointer)
    

    def glViewport(self, x, y, width, height):
        self.gl10.glViewport(x, y, width, height)
    

    def glBegin(self, i):
        self.gl10.glBegin(i)
    

    def glEnd(self):
        self.gl10.glEnd()
    

    def glVertex3f(self, f, f2, f3):
        self.gl10.glVertex3f(f, f2, f3)
    

    def glPolygonMode(self, i, i1):
        self.gl10.glPolygonMode(i, i1)
# from com.jogamp.opengl.glu.GLU import GLU
# from com.jogamp.opengl.GL import GL
# from com.jogamp.opengl.GL2 import GL2
# from java.nio.Buffer import Buffer
# from java.nio.FloatBuffer import FloatBuffer
# from java.nio.IntBuffer import IntBuffer


