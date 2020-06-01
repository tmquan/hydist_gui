/* Copyright (c) 2009-2013,  NVIDIA CORPORATION

   All rights reserved.
   Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:
   Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.
   Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer
   in the documentation and/or other materials provided with the distribution.
   Neither the name of the NVIDIA CORPORATION nor the names of its contributors may be used to endorse
   or promote products derived from this software without specific prior written permission.
   
   THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES,
   INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
   ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT,
   INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF 
   SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED 
   AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE 
   OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
*/   
 
#ifndef _CUSPARSE_OPS_HXX_
#define _CUSPARSE_OPS_HXX_

#define DOUBLE double
/* Multiplication */
static __inline__ __device__ __host__   float cuMul( float x , float y )
{
    return(x * y);
}

static __inline__ __device__ __host__  double cuMul( double x , double y )
{
    return(x * y);
}


/* Negation */
static __inline__ __device__ __host__  float cuNeg( float x )
{
    return(-x);
}

static __inline__ __device__ __host__  double cuNeg( double x )
{
    return(-x);
}



/* Addition */
static __inline__ __device__ __host__  float cuAdd( float x , float y )
{
    return(x + y);
}

static __inline__ __device__ __host__  double cuAdd( double x , double y )
{
    return(x + y);
}


/* Subtraction */
static __inline__ __device__ __host__  float cuSub( float x , float y )
{
    return(x - y);
}

static __inline__ __device__ __host__  double cuSub( double x , double y )
{
    return(x - y);
}

 
/* Division */
static __inline__ __device__ __host__  float cuDiv( float x , float y )
{
    return (x / y);
}

static __inline__ __device__ __host__  double cuDiv( double x , double y )
{
    return (x / y);
}

  

/* Fma */
static __inline__ __device__ __host__  float cuFma( float x , float y, float d )
{
    return ((x * y) + d);
}

static __inline__ __device__ __host__  double cuFma( double x , double y, double d )
{
    return ((x * y) + d);
}



/* absolute value */
static __inline__ __device__ __host__  float cuAbs( float x )
{
    return (fabsf(x));
}

static __inline__ __device__ __host__  double cuAbs( double x )
{
    return (fabs(x));
}



static __inline__ __device__ __host__  DOUBLE cuGet(int x)
{
    return (DOUBLE) x;
}



static __inline__ __device__ __host__  DOUBLE cuGet(float x)
{
    return (DOUBLE)x;
}




/*---------------------------------------------------------------------------------*/
/* Equal */
static __inline__ __device__ __host__  bool cuEqual( float x, float y )
{
    return( x == y );
}

static __inline__ __device__ __host__  bool cuEqual( double x, double y )
{
    return( x == y );
}



//-------------------------------------------------------------------------------------------------
// Trick to be able to use dynamic shared mem in templatized kernel 
/* structure used for declaring dynamic shared memory with templates */

/* specialization of the above structure for the desired types */
struct __dynamic_shmem__{
    __device__ DOUBLE * getPtr() { 
        extern __shared__ DOUBLE Sptr[];
        return Sptr;
    }
};


/*-------------------------------------------------------------------------------------------*/

// Trick to be able to use qualifier "volatile" in templatized kernels
/* functions used to handling volatile loads */


#endif
